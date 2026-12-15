# anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214 FITQ 3.0 bpw (Anemone encode) es una cuantización experimental del modelo MoE DeepSeek-V4.1-Flash-1214, publicada por el usuario `anoane` bajo licencia MIT. El repositorio no contiene el modelo completo, sino únicamente los expertos enrutados de 34 de las 40 capas MoE del modelo base, recodificados en códigos FITQ 1.0 mediante el codificador de la herramienta Anemone. El presupuesto de bytes servido es de 434.862.387.200 bytes, equivalente al layout público v3.

La particularidad del paquete es que el resto del modelo no se recodifica: las capas 9, 24-26, 28 y 29, junto con las capas MTP, conservan los expertos enrutados MXFP4 originales de DeepSeek, y todos los tensores que no son expertos son los oficiales. Además de los 34 ficheros de capa, el repositorio incluye el mapa `fitq.exl3map` con su descriptor y una receta de instalación (`anemone-tp4-fitq-1214-v0.0.14-beta.zip`) que despliega Anemone v0.0.14-beta sirviendo el mapa sobre los pesos originales mediante un split de GPU TP4_FITQ.

Su relevancia es acotada pero técnica: no es un modelo utilizable de forma autónoma, sino un artefacto de I+D orientado a reducir el coste de almacenamiento y transferencia de los expertos MoE en hardware sm_80 (CMP 170HX, A100 y similares) con una ventana de contexto de 1.048.576 tokens. El propio autor califica el split TP4_FITQ como R&D, opt-in y con pérdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, con capas MTP; cuantización FITQ 1.0 en expertos enrutados |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (según las configuraciones de cliente incluidas en la receta) |
| Tipos de cuantizacion | FITQ 1.0: t2p5 en gate/up y t3 en down (capas 0-8 y 10-20); t3 (capas 21-23, 27 y 30-39); MXFP4 original en capas 9, 24-26, 28, 29 y MTP; tensores no-expertos sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (34 ficheros de capa), índice, `quantization_config.json`, `fitq.exl3map` + descriptor, receta `.zip` |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 40 capas MoE y capas MTP (multi-token prediction). Esta publicación no entrena nada: recodifica los expertos enrutados de 34 capas con el codificador in-tree de Anemone, manteniendo el presupuesto de bytes del layout v3 (434.862.387.200 bytes servidos). Las anchuras de código son las de v3: `t2p5` en gate/up y `t3` en down para las capas 0-8 y 10-20, y `t3` para las capas 21-23, 27 y 30-39. Las capas 9, 24-26, 28 y 29, más las capas MTP, conservan los expertos MXFP4 originales, y todos los tensores no-expertos son los oficiales del modelo base.

El despliegue se realiza con Anemone v0.0.14-beta, que sirve el mapa `fitq.exl3map` sobre los pesos originales empaquetados en `original.anemone` (repositorio `anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5`, publicado en tres partes). El split de GPU `TP4_FITQ` ocupa exactamente cuatro tarjetas CMP 170HX por defecto; en otras tarjetas sm_80 (A100 y similares) es necesario pasar `--card_order` con las cuatro tarjetas en orden PCI. El sistema incluye dos etapas de autotune (`load` y lectura de filas Engram) que escriben un perfil de almacenamiento; la etapa Engram solo es relevante cuando la RAM del host no aloja las tablas de n-gramas de 195,32 GiB.

## Capacidades

- Generación de texto en un endpoint compatible con OpenAI (`/v1`, modelo `DeepSeek-V4.1-Flash-1214`).
- Contexto de hasta 1.048.576 tokens, con configuraciones de cliente incluidas para pi.dev y el harness de DeepSeek (dsh).
- Razonamiento configurable mediante `--reasoning_effort` (valor 0 en el ejemplo de arranque).
- Servicio multi-usuario con claves bearer por línea en fichero de modo 600 y endpoint `/health` sin autenticación.
- Concurrencia configurable (`--concurrency=balanced`) y control de muestreo (`--temperature`, `--top_p`).
- Solo texto: el split TP4_FITQ no sirve imágenes; para visión hay que usar el despliegue PP5.
- No se documentan en la información disponible capacidades de tool calling, function calling ni agentes multi-paso más allá de lo que aporten los clientes (pi.dev, dsh) sobre el endpoint compatible con OpenAI.

## Casos de uso

- Investigación sobre cuantización de expertos MoE: el paquete permite medir el impacto de FITQ 1.0 con anchuras `t2p5`/`t3` frente a los expertos MXFP4 originales, comparando la "golden row 54" del release con el modelo base.
- Evaluación de despliegues de bajo presupuesto de bytes en hardware sm_80: sirve para probar si 434,86 GB de expertos recodificados caben y rinden en cuatro CMP 170HX o A100 con `--card_order` ajustado.
- Pruebas de contexto largo: con 1.048.576 tokens de ventana, se pueden validar pipelines de resumen o recuperación sobre documentos extensos usando las configuraciones de pi.dev y dsh incluidas en la receta.
- Servicio interno de generación de texto: la receta instala una unidad systemd (`anemone-tp4-fitq-1214`) habilitada al arranque, con API key por usuario, adecuada para un endpoint loopback de uso interno.
- Benchmarking de latencia y throughput de carga: las etapas `autotune --stage=load` y la línea de arranque `TP load read` permiten caracterizar tiempos de carga y lecturas de filas Engram en un host concreto.
- Validación de recetas reproducibles: los scripts idempotentes (`00_check_host.sh` a `50_smoke.sh`) sirven para reproducir el despliegue desde cero y comprobar `/health`, `models` y un chat de texto como smoke test.
- Experimentación con decodificación y muestreo: el endpoint expone `temperature`, `top_p` y `reasoning_effort`, útil para comparar configuraciones de generación sobre el mismo mapa cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una "release 54 golden row" medida con Anemone v0.0.13-beta sobre este mapa, pero el texto proporcionado se corta antes de ofrecer cifras, por lo que no se reproducen números.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el presupuesto de bytes de los expertos recodificados es de 434.862.387.200 bytes (unos 405 GiB) y el split TP4_FITQ reparte la carga entre cuatro GPU.
- GPU recomendadas: cuatro CMP 170HX (sm_80) por defecto para TP4_FITQ; en otras sm_80 como A100 es obligatorio indicar `--card_order` con las cuatro tarjetas en orden PCI.
- RAM del host: las tablas de n-gramas Engram ocupan 195,32 GiB; si no caben en RAM, la etapa de autotune Engram pasa a ser relevante.
- Cabe en GPU consumer: no disponible; el despliegue documentado exige cuatro tarjetas sm_80, no se menciona soporte en RTX.
- Opciones de despliegue: Anemone v0.0.14-beta (compilado desde su tag por `10_build.sh`), con servicio systemd o arranque manual mediante `anemone serve --placement=tp4_fitq`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el arranque imprime tiempos de carga y sesiones que caben, y `autotune` mide lecturas de almacenamiento, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 FITQ 3.0 bpw (este) | no disponible | 1.048.576 | MIT | safetensors + `fitq.exl3map` | Solo expertos de 34 capas recodificados; requiere Anemone y pesos originales |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | safetensors | Modelo oficial; conserva expertos MXFP4 en todas las capas |
| anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5 | no disponible | no disponible | no disponible | `.anemone` (3 partes) + `tokenizer.bin` | Empaquetado original para PP5; soporta visión, a diferencia de TP4_FITQ |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparados en la información proporcionada, por lo que la comparación se limita a formato, licencia y modo de despliegue.

## Limitaciones y advertencias

- El split TP4_FITQ es R&D, opt-in y con pérdida de calidad según el propio autor; no es un despliegue de producción validado.
- El repositorio no es autónomo: necesita los pesos originales empaquetados (`original.anemone` en tres partes) y `tokenizer.bin` del repositorio PP5, además de Anemone v0.0.14-beta.
- Las claves de demostración del zip (`demo-pi`, `demo-dsh`, `demo-alice`, `demo-bob`) son públicas para cualquiera que tenga el zip; deben sustituirse antes de exponer el endpoint fuera de loopback.
- Solo texto en TP4_FITQ: no sirve imágenes; para visión hay que usar PP5.
- El mapa registra la ruta `/opt/anemone/data_1214`; desviarse de ella requiere recolocar o enlazar el mapa.
- La cuantización FITQ 1.0 con anchuras `t2p5`/`t3` introduce pérdida frente a los expertos MXFP4 originales en las capas recodificadas.
- Sin perfil de almacenamiento ajustado, el motor usa valores por defecto (`storage: no tuned storage profile`), lo que puede degradar tiempos de carga.
- No hay información sobre idiomas soportados, sesgos ni tasas de alucinación en la documentación disponible.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Repositorio Anemone: https://github.com/anoane/anemone
- Pesos originales empaquetados (PP5): https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5
