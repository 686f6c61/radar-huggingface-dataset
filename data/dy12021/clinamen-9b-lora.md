# dy12021/Clinamen-9B-LoRA

## Resumen

Clinamen 9B LoRA es un adaptador LoRA de bajo rango publicado por el usuario dy12021 sobre el modelo base `unsloth/Qwen3.5-9B-Base`. No es un modelo completo, sino un conjunto de pesos PEFT de 18,16 MB que se monta sobre el decodificador de texto de Qwen3.5-9B con el fin de especializarlo en escritura creativa en chino: convertir un tema o una propiedad concreta en asociaciones practicas o en una linea de descriptores de direccion artistica para ilustracion y animacion por codigo.

El modelo resuelve un problema muy acotado: la generacion de "estilo" y asociaciones creativas con formato estricto (una sola linea, entre 5 y 9 grupos separados por comas, sin anadir objetos ajenos a la escena). Para ello se entrena un adaptador pequeno sobre las capas 24 a 31 del transformer, con 4.538.368 parametros entrenables, y se complementa con un script de decodificacion que controla el rango de muestreo del primer token de la respuesta.

Su relevancia es metodologica mas que de escala: demuestra que un adaptador de ~4,5 M de parametros, entrenado con 240 ejemplos sinteticos en chino y en dos RTX 3080 de 20 GB, puede triplicar la tasa de cumplimiento de restricciones literales frente al modelo base (239/300 frente a 128/300 en su evaluacion interna). El repositorio se creo el 27 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre decoder transformer Qwen3.5 (clase `Qwen3_5ForCausalLM`); 42 modulos LoRA en proyecciones de atencion y MLP de las capas 24 a 31 |
| Parametros totales | No disponible para el adaptador en conjunto; el adaptador tiene 4.538.368 parametros entrenables en 84 tensores FP32. Parametros del modelo base: no disponible (denominacion comercial 9B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el ejemplo de carga usa BF16 y el adaptador se entrenó con pesos FP32. No se documentan versiones GGUF ni cuantizadas |
| Idiomas soportados | Chino (`zh`) |
| Licencia | No disponible (la model card no declara licencia) |
| Formato de pesos | Safetensors (PEFT), con ficheros `adapter_*` y configuracion; libreria `peft` |

Configuracion del adaptador: LoRA con rank 8, alpha 16 y dropout 0. Entorno de entrenamiento y recarga declarado: Python 3.11, PyTorch 2.11.0, Transformers 5.15.0, PEFT 0.19.1, Accelerate 1.12.0 y Safetensors 0.8.0.

## Arquitectura y entrenamiento

El adaptador se anade a un decodificador transformer denso de la familia Qwen3.5, cuya clase de carga debe ser `Qwen3_5ForCausalLM` para que PEFT coincida con las rutas de modulos entrenadas. Se insertan 42 modulos LoRA (rank 8, alpha 16) exclusivamente sobre proyecciones de atencion y de MLP de las capas 24 a 31, dejando congelado el resto del modelo en BF16. El repositorio no aporta detalles adicionales sobre atencion, dimensiones de cabeza, tokenizador ni ventana de contexto del modelo base.

Los datos son sinteticos y en chino, generados con Codex y divididos por familias de escenarios: 144 ejemplos de generacion directa y 96 ejemplos emparejados de extraccion de propiedades en el conjunto de entrenamiento, y 60 ejemplos en el conjunto de desarrollo. El entrenamiento se hizo con AdamW (learning rate 0,0001, weight decay 0,01), batch global 8, semilla 83 y 3 epocas sobre 2 x RTX 3080 de 20 GB. La seleccion de checkpoint se hizo por la log-verosimilitud negativa media de los tokens de respuesta en desarrollo, que bajo de 4,065 a 3,324 al elegir la epoca 2. No se documenta RLHF, DPO ni reward modeling. El Proyecto se apoya en un "Agent Skill" externo (directorio `skills/clinamen`) que implementa en tiempo de inferencia el muestreo de nucleo sobre vocabulario valido y la extraccion uniforme del primer token de la respuesta entre los rangos 5 y 20; cargar el adaptador directamente con PEFT no activa esas estrategias.

## Capacidades

- Generacion de texto creativo en chino: asociaciones practicas a partir de un tema y una propiedad transferible.
- Direccion artistica en una linea: genera entre 5 y 9 grupos visuales separados por comas, orientados a ilustracion y a animacion por codigo.
- Extraccion de propiedades: el entrenamiento incluye 96 ejemplos emparejados de extraccion de atributos transferibles a partir de una escena.
- Cumplimiento de formato y restricciones literales: la evaluacion mide la generacion de una primera linea con el patron y las exclusiones indicadas en el prompt (por ejemplo, "排除植被").
- Decodificacion controlada: el flujo del skill permite fijar temperatura, top-p y rango de ranked sampling para el primer token.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Direccion de arte para ilustracion: dado un tema y una propiedad visual, obtener de una sola pasada una linea de descriptores cromaticos y de textura (el ejemplo de la model card devuelve "赭红岩壁，灰白薄层，错边细缝，硬边投影，暖黄斜光") que se pasa tal cual a un ilustrador o a un modelo de generacion de imagen.
- Animacion por codigo: generar lineas de estilo de 5 a 9 antecedentes para sketches tipo p5.js, Processing o shaders, donde una frase corta define paleta, trazo y composicion para un renderizador externo.
- Ideacion de contenidos divulgativos: el primer ejemplo del skill usa el tema "como conseguir que los nuevos companeros se atrevan a preguntar" para producir asociaciones utiles como punto de partida de guiones o articulos.
- Fomento de defectos creativos dirigidos: la extraccion de propiedades permite extraer un atributo transferible de una imagen de referencia y reutilizarlo en una escena completamente distinta ("error de alineacion de capas" transplantado a un acantilado), lo que resulta util en ejercicios de diseno o talleres visuales.
- Generacion de variantes con control de novedad: el muestreo uniforme entre los rangos 5 y 20 del primer token evita la salida dominante y entrega alternativas menos obvias para un mismo prompt, util en fases de brainstorming de campaña.
- Filtrado previo de descriptores en pipeline de produccion: por su tamano reducido (adaptador de 18,16 MB) puede cargarse sobre el decodificador base ya desplegado y usarse como preprocesador de prompts de imagen o de animacion antes de pasarlos al renderizador final.
- Referencia metodologica para especializacion por dominio: es un caso reproducible de fine-tuning con LoRA r=8 sobre un modelo 9B con 240 ejemplos sinteticos y seleccion por NLL de tokens de respuesta, util como plantilla para proyectos propios de formato estricto.

## Benchmarks y rendimiento

Evaluacion interna del autor: 60 prompts con 40 familias de escenarios, 5 semillas por prompt, contando el numero de primeros-token/lineas que cumplen el formato y las restricciones literales. Ambas ramas usaron el mismo prompt, las mismas plantillas y el mismo procedimiento de decodificacion heredado; no se usaron ranker ni juez. La comparativa es anterior al muestreo de vocabulario abierto del skill actual.

| Tarea | Base | Clinamen v1 |
|---|---:|---:|
| Direccion artistica para ilustracion | 53/100 | 89/100 |
| Direccion artistica para animacion | 64/100 | 88/100 |
| Asociacion creativa | 11/100 | 62/100 |
| Total | 128/300 | 239/300 |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de ningun benchmark estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador requiere descargar el modelo base aparte, por lo que los requisitos dominantes son los de `unsloth/Qwen3.5-9B-Base`.
- Entrenamiento: 2 x RTX 3080 de 20 GB, batch global 8, BF16 con decodificador congelado y adaptador en FP32.
- Inferencia: la model card indica una tarjeta CUDA compatible con BF16; no se publica la VRAM medida de inferencia ni cifras de latencia o throughput.
- GPU recomendadas: tarjetas con al menos 20 GB de VRAM coherentemente con el entorno de entrenamiento (RTX 3080 20 GB, A100, H100); no se especifica un minimo exacto.
- Opciones de despliegue: carga directa con Transformers (`Qwen3_5ForCausalLM`) mas `PeftModel`, o el flujo de "Agent Skill" del repositorio GitHub que aplica su propio muestreo; llama.cpp, Ollama, vLLM y TGI no estan documentados para este adaptador.
- No se documenta la existencia de una version cuantizada que pudiera reducir la huella de memoria.

## Comparativa con modelos similares

No se dispone de datos para comparar el adaptador con modelos de distinto tamano, cuantizaciones o fusiones LoRA. Los unicos elementos comparables presentes son el modelo base y el propio adaptador en sus dos configuraciones de decodificacion, cubiertos en la seccion de benchmarks.

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Clinamen 9B LoRA (v1) | Qwen3.5-9B-Base | 4.538.368 entrenables en adaptador | No disponible | No disponible | Hugging Face y ModelScope |
| unsloth/Qwen3.5-9B-Base | Modelo completo | 9B (denominacion) | No disponible | No disponible | Hugging Face y ModelScope |
| Alternativas de escritura creativa en chino | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card reconoce que las asociaciones bien formadas pueden resultar forzadas o poco naturales, y que los descriptores visuales pueden introducir objetos ajenos a la escena.
- Temperaturas altas o la exclusion persistente de los tokens mas probables pueden romper el formato de salida.
- No se ha realizado evaluacion de preferencia humana; los resultados de la tabla miden solo formato y restricciones literales.
- El modelo esta entrenado y orientado solo a chino; no se documenta rendimiento en otros idiomas.
- La licencia no esta declarada en el repositorio, lo que impide evaluar su uso comercial sin consultar con el autor y con la licencia del modelo base.
- El adaptador no funciona por si solo: requiere `unsloth/Qwen3.5-9B-Base` y la clase de carga `Qwen3_5ForCausalLM`; usar otra clase puede provocar que PEFT no encuentre los modulos.
- Las instrucciones de decodificacion del skill (top-p, rango uniforme de 5 a 20 en el primer token) no se aplican al cargar solo el adaptador; sin ellas el comportamiento distara de la evaluacion descrita.
- No hay datos publicados sobre sesgos sociales, alucinacion medida, rendimiento en contextos largos ni latencia en produccion.
- El proyecto declara pesar los cuatro shards del modelo base mediante SHA-256 en dos revisiones fijadas, pero la reproducibilidad final depende de fijar tambien las versiones de Transformers y PEFT indicadas.
- Publicado el 27 de diciembre de 2026, con cero descargas y cero "likes": no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dy12021/Clinamen-9B-LoRA
- Modelo en ModelScope: https://modelscope.cn/models/dy12021/Clinamen-9B-LoRA
- Repositorio del proyecto y skill: https://github.com/dy12021/clinamen
- Directorio del Agent Skill: https://github.com/dy12021/clinamen/tree/main/skills/clinamen
- Modelo base en Hugging Face (revision fija): https://huggingface.co/unsloth/Qwen3.5-9B-Base/tree/641267280e8641ddcc70365a45b702d8396a37bf
- Modelo base en ModelScope: https://modelscope.cn/models/unsloth/Qwen3.5-9B-Base
