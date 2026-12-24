# anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw

## Resumen
DeepSeek-V4.1-Flash-1214 FITQ 3.0 bpw es una cuantizacion del modelo DeepSeek-V4.1-Flash-1214 (revision `8108c1f4`) publicada por el usuario anoane. El repositorio no contiene un modelo autonomo completo, sino los expertos enrutados de 34 de las 40 capas MoE del modelo base, recodificados en codigos FITQ 1.0 mediante el encoder integrado de Anemone. El presupuesto de bytes del layout v3 publico es de 434.862.387.200 bytes servidos, con un tamano total de repositorio de 163,1 GB en formato safetensors.

La pieza clave es que las capas 9, 24-26, 28 y 29, junto con las capas MTP, conservan los expertos enrutados MXFP4 originales de DeepSeek, y todos los tensores que no son de expertos son los oficiales sin recodificar. El repositorio incluye ademas el mapa que sirve los expertos (`fitq.exl3map` con su descriptor) y una receta de instalacion (`anemone-tp4-fitq-1214-v0.0.14-beta.zip`) que construye Anemone v0.0.14-beta, descarga el pack `.anemone` de los pesos originales y monta un servicio systemd con endpoint compatible con OpenAI. Todo ello bajo licencia MIT.

Su relevancia es de nicho pero tecnica: permite servir el modelo base en un reparto TP4 con cuatro GPU sm_80 (por defecto CMP 170HX) a un coste de memoria mucho menor que los pesos originales, a cambio de una cuantizacion agresiva y de un split marcado explicitamente como I+D, opt-in y con perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base DeepSeek-V4.1-Flash-1214); cuantizacion de expertos enrutados en codigos FITQ 1.0 |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (segun la configuracion de clientes incluida en la receta) |
| Tipos de cuantizacion | FITQ 3.0 bpw hibrido: capas 0-8 y 10-20 con t2p5 en gate/up y t3 en down; capas 21-23, 27 y 30-39 con t3. Capas 9, 24-26, 28, 29 y MTP mantienen MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio) + pack `.anemone` externo para servir; mapa `fitq.exl3map` |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) denominado DeepSeek-V4.1-Flash-1214, con al menos 40 capas MoE y capas MTP (multi-token prediction). Esta cuantizacion no reentrena nada: aplica codificacion FITQ 1.0 generada por el encoder de Anemone sobre los expertos enrutados de 34 de las 40 capas MoE, dejando intactos los expertos MXFP4 de las capas 9, 24-26, 28 y 29 y de las capas MTP, asi como todos los tensores no expertos (atención, embeddings, normas, etc.).

La anchura de codigo sigue el layout v3: las capas 0-8 y 10-20 usan t2p5 en las proyecciones gate y up y t3 en down; las capas 21-23, 27 y 30-39 usan t3 en todas. El resultado se sirve mediante un mapa (`fitq.exl3map`) que Anemone aplica sobre los pesos originales (`original.anemone`) en un reparto TP4_FITQ. La receta menciona ademas "Engram row reads" con 195,32 GiB de tablas de n-gramas y una etapa de autotune especifica, lo que apunta a un componente tipo Engram/n-grama de memoria externa, pero sus detalles no estan disponibles en la informacion proporcionada. No se indican datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto en modo texto puro; el split TP4_FITQ no sirve imagenes (para vision hay que usar el reparto PP5).
- Conversacion multi-turno con ventana de 1.048.576 tokens, segun las configuraciones de clientes incluida en la receta.
- Compatibilidad con la API OpenAI (`/v1`), con modelo expuesto como `DeepSeek-V4.1-Flash-1214`.
- Soporte de clientes tipo pi.dev y DeepSeek harness (dsh) incluidos en la receta.
- Control de `reasoning_effort` (valor 0 en el ejemplo) y parametros de muestreo (`temperature`, `top_p`).
- Capacidades de tool calling, agentes, codigo, matematicas o multilingues: no disponibles como afirmacion explicita en la informacion proporcionada.

## Casos de uso
- Servicio local de generacion de texto con API compatible OpenAI: se levanta con `anemone serve --placement=tp4_fitq` en `127.0.0.1:8321`, util para entornos donde ya existe un cliente OpenAI y se quiere evitar adaptadores propios.
- Procesamiento de documentos muy largos: la ventana de 1.048.576 tokens permite ingestas de libros completos, repositorios de codigo o expedientes extensos en una sola sesion, sin trocear el contenido.
- Despliegue en hardware sm_80 de bajo coste: al reducir los expertos a 3,0 bpw, el modelo puede servirse en cuatro CMP 170HX o en cuatro A100 especificando `--card_order`, lo que habilita laboratorios y pruebas internas sin cluster H100.
- Evaluacion comparativa de cuantizacion: util como referencia para medir la perdida de calidad frente a los pesos originales, cambiando entre el mapa FITQ y los expertos MXFP4 o el reparto PP5.
- Automatizacion de evaluacion con autotune: scripts idempotentes (`00_check_host.sh` a `50_smoke.sh`) que detectan el orden PCI de las tarjetas, construyen Anemone desde tag y validan `/health` y una conversacion, adecuados para pipelines de despliegue reproducibles.
- Despliegue gestionado como servicio: la unidad systemd `anemone-tp4-fitq-1214` arranca en el boot con fichero de claves en modo 600, util para endpoints internos con autenticacion bearer por usuario.
- Ajuste de lectura de tablas Engram: la etapa de autotune `--stage=load` genera un perfil de almacenamiento cuando las tablas de n-gramas de 195,32 GiB no caben en RAM, escenario de servidores con memoria limitada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card que aparece esta truncada justo al comienzo de la seccion "Quality", donde menciona una "golden row" medida con Anemone v0.0.14-beta, pero sin cifras.

## Requisitos de hardware
- VRAM estimada: no disponible. El repositorio ocupa 163,1 GB y el reparto de servicio es TP4 (cuatro GPU), pero no se publica el reparto de memoria por tarjeta.
- GPU recomendadas: cuatro GPU NVIDIA sm_80. Por defecto, exactamente cuatro CMP 170HX; en otras sm_80 como A100 hay que pasar `--card_order` con las cuatro tarjetas en orden PCI.
- Almacenamiento: el pack original `.anemone` se publica en tres partes que deben unirse en orden; la receta exige un directorio de datos (`/opt/anemone/data_1214`) con `original.anemone`, `tokenizer.bin` y la carpeta `fitq_1214/`.
- RAM: las tablas de n-gramas Engram suman 195,32 GiB; si no caben en RAM, el arranque lo indica y conviene ejecutar la etapa de autotune correspondiente.
- Opciones de despliegue: Anemone v0.0.14-beta mediante los scripts de la receta o `anemone serve`; vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponibles. El arranque imprime tiempos de carga por sesion (`tp load read`) y `engram step io`, pero no se publican cifras.
- Vision: no disponible en TP4_FITQ; requiere el reparto PP5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original, revision 8108c1f4) | No disponible | No disponible | oficial | No disponible en la informacion proporcionada | Expertos MXFP4 en las 40 capas MoE; referencia de calidad |
| DeepSeek-V4.1-Flash-1214 FITQ 3.0 bpw (este) | No disponible | 1.048.576 tokens | safetensors + `.anemone` | MIT | Cuantizacion lossy de 34 capas; TP4 en sm_80 |
| anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5 | No disponible | No disponible | `.anemone` (3 partes) | No disponible en la informacion proporcionada | Pack de pesos originales; soporta vision |
| Cuantizaciones GGUF de terceros del modelo base | No disponible | No disponible | GGUF | No disponible | No hay datos proporcionados |

## Limitaciones y advertencias
- No es un modelo autonomo: requiere el pack `.anemone` del repositorio `anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5`, el tokenizador y la instalacion de Anemone v0.0.14-beta.
- El reparto TP4_FITQ es I+D, opt-in y con perdida; no hay cifras publicas de la degradacion frente a los pesos originales.
- Cuantizacion muy agresiva (3,0 bpw medio en expertos); el codigo t2p5 es especialmente comprimido.
- Solo texto: no sirve imagenes en este reparto; para vision hay que usar PP5.
- Las claves demo incluidas en el zip son publicas para cualquiera que tenga el zip; hay que reemplazarlas antes de exponer el endpoint fuera de loopback.
- El fichero de claves debe tener permisos 600; un cambio de usuario requiere reiniciar el servicio.
- Hardware restringido: sm_80 (CMP 170HX o A100 con `--card_order`); no se documenta soporte en sm_89 o sm_90.
- Las tablas Engram de 195,32 GiB pueden no caber en RAM, lo que degrada la latencia de lectura.
- Idiomas soportados, sesgos y riesgo de alucinacion no estan documentados en la informacion disponible.
- El modelo base y sus datos de entrenamiento no se detallan aqui; la licencia MIT del repositorio aplica a esta redistribucion, conviene verificar los terminos del modelo base antes de uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Pack de pesos originales (PP5): https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5
- Anemone (codigo): https://github.com/anoane/anemone
- Receta incluida en el repositorio: `anemone-tp4-fitq-1214-v0.0.14-beta.zip`
- Endpoint local de referencia: `http://127.0.0.1:8321/v1`
