# nativ-community/medgemma-2-26B-A4B-it-4bit

## Resumen

MedGemma 2 26B-A4B it 4bit es una cuantizacion en formato MLX del modelo multimodal medico MedGemma 2 26B-A4B-it de Google, publicada por la comunidad nativ-community. El checkpoint original esta construido sobre Gemma 4 y combina comprension de texto e imagen de dominio medico con razonamiento y tool calling nativo, orientado al desarrollo de aplicaciones de salud que se ejecutan localmente en Apple silicon. Esta version reduce los pesos a 4 bits afines (tamano de grupo 64) para rebajar el almacenamiento a 15,35 GB manteniendo el codificador de vision y las proyecciones multimodales en coma flotante original.

El modelo original es un mixture-of-experts (MoE) con 25.200 millones de parametros totales y aproximadamente 3.800 millones activos por token, segun Google. La configuracion de contexto alcanza los 262.144 tokens compartidos entre entrada y salida, aunque Google valida el contexto largo hasta 128K tokens en ambos tamanos de modelo. Los pesos reales del repositorio suman 25.805.936.206 parametros.

La relevancia de esta ficha radica en que permite desplegar un modelo medico multimodal de gran tamano en hardware de consumo con arquitectura Apple (MLX), algo poco habitual en el ecosistema de modelos medicos. Ahora bien, se trata de una cuantizacion de terceros con solo dos descargas registradas y sin evaluaciones clinicas propias: las comprobaciones del autor se limitan a carga e inferencia basica, no a exactitud clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) sobre Gemma 4, multimodal (texto, imagen y video de entrada) |
| Parametros totales | 25.805.936.206 (25,2B segun Google) |
| Parametros activos | Aproximadamente 3,8B por token |
| Longitud de contexto | 262.144 tokens compartidos entre entrada y salida; validacion de contexto largo reportada por Google hasta 128K tokens |
| Tipos de cuantizacion | Afin 4 bits, tamano de grupo 64; routers MoE en afin 8 bits/grupo 64; vision encoder, proyecciones multimodales y parametros no cuantizables en coma flotante original |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (health-ai-developer-foundations), con politica de usos prohibidos |
| Formato de pesos | Safetensors en formato MLX (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal construido sobre Gemma 4. La entrada admite texto, imagenes y video, y la salida es exclusivamente texto. La componente de vision se mantiene en precision original tras la cuantizacion, mientras que los enrutadores del MoE se conservan en 8 bits para preservar la seleccion de expertos; solo las matrices de pesos principales se comprimen a 4 bits afines con grupo 64. Esta estrategia de cuantizacion mixta busca limitar la degradacion en las partes mas sensibles del modelo.

No se dispone en la informacion proporcionada de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona razonamiento (modo thinking, activable con la opcion correspondiente en MLX-VLM) y tool calling nativo como capacidades del modelo original, pero no detalla el proceso de alineamiento. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en dominio medico, con modo de razonamiento activable (etiquetas think) que requiere reservar tokens suficientes para el razonamiento y la respuesta final.
- Comprension de imagenes medicas: extraccion de campos de informes de laboratorio, recetas e imagenes de documentos clinicos.
- Entrada de video ademas de texto e imagen.
- Tool calling y function calling nativo, orientado a conectar herramientas externas.
- Integracion con flujos de agentes: consultas FHIR, recuperacion SQL y ejecucion de codigo Python.
- Resumen de historiales clinicos y respuesta a preguntas fundamentadas en referencias proporcionadas por el usuario.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion estructurada de informes de laboratorio: dado el prompt de ejemplo de la model card, el modelo recibe la imagen de un informe y devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando en null los campos ausentes. Es adecuado por su comprension de imagen y su salida de texto estructurada.
- Resumen de historiales clinicos: con la ventana de 262.144 tokens puede procesar documentos extensos de un paciente y condensarlos en un resumen, aunque conviene limitarse al rango validado de 128K tokens.
- Preguntas fundamentadas en referencias (RAG clinico): el usuario aporta guias o articulos en el contexto y el modelo responde citando ese material, lo que reduce el riesgo de respuestas sin respaldo documental.
- Agentes con acceso a FHIR: mediante tool calling, el modelo puede emitir llamadas a un servidor FHIR para recuperar observaciones o medicaciones y razonar sobre los resultados en varios pasos.
- Extraccion de datos de recetas e imagenes de documentos: lectura de recetas manuscritas o impresas para poblar formularios, usando el codificador de vision en precision original.
- Prototipado local en Apple silicon: investigadores que desarrollan y validan pipelines de salud en un Mac pueden ejecutar el modelo con MLX-VLM sin infraestructura de GPU en la nube, gracias a los 15,35 GB de pesos.
- Automatizacion de consultas SQL sobre bases de datos clinicas: el modelo traduce preguntas en lenguaje natural a consultas y las ejecuta mediante herramientas externas, con el razonamiento multi-paso como soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las evaluaciones del modelo original de Google, pero no reproduce cifras ni ofrece mediciones propias de la version cuantizada.

## Requisitos de hardware

- VRAM/almacenamiento de pesos: 15,35 GB en disco para el checkpoint 4 bits; la memoria en tiempo de ejecucion debe sumar la cache de conversacion y los buffers de trabajo, por lo que el consumo real supera esa cifra.
- Hardware objetivo: Apple silicon con MLX; no se documenta soporte para CUDA ni para GPUs NVIDIA en esta version.
- GPU de consumo: no aplica en el sentido habitual; el modelo esta pensado para Macs con memoria unificada suficiente, no para RTX 4090 ni similares con MLX.
- Despliegue: MLX-VLM (pip install -U mlx-vlm) con el modulo mlx_vlm.generate; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados por Google: temperature 1.0, top-p 0.95, top-k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato/entorno |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B it 4bit (este) | 25,2B totales / ~3,8B activos | 262.144 tokens (validado 128K) | Texto, imagen, video | Health AI Developer Foundations | MLX 4 bits |
| google/medgemma-2-26B-A4B-it (original) | 25,2B totales / ~3,8B activos | 262.144 tokens (validado 128K) | Texto, imagen, video | Health AI Developer Foundations | Safetensors en coma flotante |
| Otras variantes MLX de MedGemma 2 de nativ-community | No disponible | No disponible | No disponible | Health AI Developer Foundations | MLX |

No se dispone de datos de rendimiento comparado entre estas variantes ni con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un punto de partida para desarrollo de aplicaciones: las salidas requieren verificacion independiente y no estan destinadas a guiar directamente diagnostico, tratamiento o manejo de pacientes.
- La cuantizacion puede afectar a las salidas; las comprobaciones del autor se limitan a carga e inferencia basica y no miden exactitud clinica.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente critico en contexto medico.
- Solo dos descargas y cero likes en el momento de la ficha: comunidad y validacion externa minimas.
- Licencia Health AI Developer Foundations con politica de usos prohibidos; es necesario revisar los terminos y la politica antes de cualquier uso comercial.
- Idiomas soportados no documentados en esta ficha.
- Contexto validado por Google hasta 128K tokens, aunque la configuracion permita 262.144; conviene no superar el rango validado.
- Dependencia del ecosistema Apple/MLX: no hay soporte documentado para GPUs NVIDIA en este checkpoint.
- El modo de razonamiento consume tokens adicionales; hay que dimensionar max-tokens para razonamiento y respuesta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/medgemma-2-26B-A4B-it-4bit
- Modelo original de Google: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Coleccion de variantes MLX de MedGemma 2: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Terminos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Demo y plataforma del autor: https://runnativ.ai/
