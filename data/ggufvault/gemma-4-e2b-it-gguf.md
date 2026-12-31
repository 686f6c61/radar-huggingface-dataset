# ggufvault/gemma-4-E2B-it-GGUF

## Resumen

`ggufvault/gemma-4-E2B-it-GGUF` es el repositorio de cuantizaciones GGUF estáticas generadas con llama.cpp a partir del modelo multimodal `google/gemma-4-E2B-it`, publicado por el usuario ggufvault. El modelo base pertenece a la familia Gemma 4 de Google y está diseñado para tareas de imagen-texto-a-texto (pipeline `image-text-to-text`) con arquitectura `Gemma4ForConditionalGeneration`, lo que implica un componente de visión acoplado a un decoder de lenguaje.

El modelo base cuenta con aproximadamente 5.120 millones de parámetros según la model card (los metadatos del Hub reportan 4.647.450.147 parámetros de pesos completos), y el repositorio incluye cuantizaciones en Q8_0, Q6_K, Q5_K_M y Q4_K_M junto con el proyector multimodal (`mmproj`) necesario para procesar imágenes. El tamaño total del repositorio es de 17,9 GB, lo que refleja la suma de todas las variantes cuantizadas publicadas.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo multimodal de la familia Gemma 4 en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI, sin necesidad de GPU de datacenter. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar la licencia del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, imagen-texto-a-texto) |
| Parametros totales | 5,12 B según model card; 4.647.450.147 según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para visión) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Gemma4ForConditionalGeneration`, un transformer multimodal que combina un encoder de visión con un decoder de lenguaje para tareas de imagen-texto-a-texto. La model card no detalla el número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa; estos datos no están disponibles en la información proporcionada.

Respecto al entrenamiento, la información disponible corresponde únicamente al proceso de cuantización, no al entrenamiento del modelo base. Las cuantizaciones se generaron con llama.cpp usando el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración fueron `--chunks 40` y `--chunk 512`, equivalentes a unos 20.480 tokens de calibración. La plantilla de chat embebida es la "Gemma 4 Turn Format" copiada del modelo base, con tokens de parada `<turn|>` y `<eos>`, y está preparada para `--jinja`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multi-turno mediante la plantilla Gemma 4 Turn Format.
- Procesamiento de imágenes: el pipeline declarado es `image-text-to-text` y el repositorio incluye `mmproj`, lo que habilita entrada de imagen junto con texto.
- Soporte de tool calling / function calling: la plantilla Jinja embebida incluye macros para formatear parámetros de herramientas (`format_parameters`), lo que indica soporte estructurado de llamadas a funciones.
- Soporte de razonamiento multi-paso y contenido de tipo thinking, según se desprende de los comentarios de la plantilla sobre "thinking content-ordering" y de la inclusión de CoT en el corpus de calibración.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado en el repositorio).
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con infraestructura de inferencia gestionada.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente multimodal local en escritorio: el modelo puede recibir una captura de pantalla o una foto junto con una pregunta en texto y responder de forma conversacional, ejecutándose en llama.cpp o LM Studio sin conexión a la nube, gracias a la cuantización Q4_K_M y al proyector `mmproj`.
- Atención al cliente con entrada de imagen: en un flujo de soporte técnico, el usuario puede adjuntar una imagen de un error o producto y el modelo responde con contexto multi-turno usando la plantilla Gemma 4 Turn Format, que gestiona cierres de turno y system prompt.
- Automatización de agentes con tool calling: la plantilla embebida formatea parámetros de funciones, por lo que el modelo puede integrarse en pipelines de agentes que invocan APIs externas (búsqueda, cálculo, consultas a bases de datos) en varios pasos.
- Generación y revisión de código asistida: el corpus de calibración incluye instrucciones de código Python (`python_code_instructions_18k_alpaca`), lo que hace al modelo adecuado para autocompletado, explicación y depuración de fragmentos de código en un IDE local.
- Razonamiento matemático paso a paso: la inclusión de `gsm8k` en la calibración sugiere capacidad para resolver problemas aritméticos con cadena de pensamiento, útil en herramientas educativas o de cálculo asistido.
- Procesamiento de documentos con imágenes en local: digitalización y descripción de capturas, diagramas o formularios en entornos con requisitos de privacidad, donde no se puede enviar la imagen a un servicio externo.
- Prototipado de aplicaciones any-to-any: el tag `any-to-any` y el pipeline multimodal permiten construir demos de entrada mixta imagen+texto con Open WebUI o Jan como interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye el tag `eval-results`, pero no se han proporcionado tablas con métricas concretas (MMLU, HumanEval, GSM8K u otras) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, para ~5,12 B parámetros): Q8_0 aproximadamente 5,5-6 GB; Q6_K aproximadamente 4,5-5 GB; Q5_K_M aproximadamente 4-4,5 GB; Q4_K_M aproximadamente 3,5-4 GB. Añadir margen para el `mmproj` y la caché KV.
- GPU recomendadas: para Q8_0, GPU con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para Q4_K_M, GPU con 6 GB (RTX 3060, RTX 2060) o incluso inferencia parcial en CPU.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060, RTX 4070, RTX 4090 y equivalentes; en GPUs de 6-8 GB conviene usar Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es compatible con endpoints gestionados según el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-it-GGUF (esta ficha) | ~5,12 B | no disponible | Sí (imagen-texto) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E2B-it (modelo base) | ~5,12 B | no disponible | Sí | Apache 2.0 (según repo) | Pesos originales en Hugging Face |
| ggufvault/gemma-4-E2B-it-i1-GGUF | ~5,12 B | no disponible | Sí | Apache 2.0 | GGUF iQuant en Hugging Face |

No se dispone de datos de rendimiento ni de contexto para comparar con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; conviene revisar la model card del modelo base `google/gemma-4-E2B-it` para detalles sobre sesgos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en este repositorio.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están informados, por lo que no se puede garantizar un rendimiento multilingüe ni ventanas largas.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero es responsabilidad del usuario verificar la licencia del modelo base original y de los datasets de calibración empleados.
- Caveat de cuantización: las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto a los pesos originales; para tareas sensibles conviene usar Q8_0 o los pesos originales.
- El campo de idiomas no está informado en el repositorio, lo que impide confirmar el soporte de castellano u otros idiomas.
- La plantilla de chat requiere `--jinja` en llama.cpp para funcionar correctamente con tool calling y contenido de razonamiento.
- Los metadatos del Hub (4.647.450.147 parámetros) y la model card (5,12 B) no coinciden; conviene tratar el dato con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Linaje upstream: https://huggingface.co/google/gemma-4-E2B
- Variantes iQuant: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
