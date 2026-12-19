# GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q6_K

## Resumen

cua-s1-4b-0.2-GGUF-Q6_K es una cuantizacion en formato GGUF (Q6_K) del modelo Cua-S1 4B 0.2, un modelo vision-language orientado a "computer use" desarrollado originalmente por cua-ai y redistribuido por GCSA-AiLab. El modelo parte de la base Qwen3.5-4B, sobre la que se ha fusionado un adaptador LoRA multimodal de rango 16 entrenado para seleccionar la siguiente accion o control a partir de una captura de pantalla y una lista de candidatos.

La tarea concreta que resuelve es el control de interfaces graficas: dado un objetivo en lenguaje natural, una captura de pantalla y un conjunto numerado de controles candidatos, el modelo devuelve el numero del control a pulsar. La aplicacion anfitriona ejecuta la accion, captura una nueva pantalla y vuelve a consultar al modelo, formando un bucle de agente.

Es relevante porque ofrece una alternativa ligera (4B parametros, ~3,85 GiB en Q6_K) para automatizacion de escritorio y pruebas de interfaz, ejecutable en hardware de consumo, con licencia Apache-2.0 y sin necesidad de cargar un adaptador separado gracias a la fusion del LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: Qwen3.5-4B con modelo de lenguaje de 32 capas y codificador de vision de 24 capas, mas LoRA multimodal fusionado de rango 16 |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; hasta 1.010.000 con YaRN. Cua no ha publicado un limite probado especifico |
| Tipos de cuantizacion | Q6_K (esta variante); el archivo de proyecto de vision se distribuye en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal Q6_K y proyector de vision `mmproj` F16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, con un modelo de lenguaje de 32 capas y un codificador de vision de 24 capas. Cua entreno adaptadores LoRA separados para texto y para multimodal; GCSA-AiLab ha fusionado el adaptador multimodal (rango 16) en el modelo base, de modo que el resultado funciona sin adaptador externo. El pipeline declarado es `image-text-to-text`.

La entrada es una tarea, una captura de pantalla y una lista de acciones candidatas; la salida es el control o accion seleccionada. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento sobre instrucciones de tarea.
- Comprension de imagenes (capturas de pantalla) mediante el codificador de vision y el proyector `mmproj` F16.
- Seleccion de controles o acciones a partir de un conjunto numerado de candidatos (tarea principal de computer use).
- Soporte de conversaciones multi-turno en el bucle agente-aplicacion (captura, accion, nueva captura).
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no documentado.
- Modo de razonamiento explicito ("thinking"): no documentado.
- Vision: si, limitada al proposito de computer use segun la documentacion.

## Casos de uso

- Automatizacion de escritorio: el modelo recibe la pantalla actual y los controles numerados, devuelve el indice del control a pulsar y la aplicacion ejecuta el clic, repitiendo el ciclo hasta completar la tarea.
- Pruebas de interfaz (UI testing): integrado en pipelines de QA, permite validar flujos de usuario sobre capturas reales seleccionando botones y campos por su indice.
- Asistentes de accesibilidad: traduce instrucciones en lenguaje natural a acciones concretas sobre la interfaz para usuarios con dificultades motoras.
- RPA ligera: sustituye scripts fragiles por un agente que interpreta la pantalla y elige controles, adaptandose a cambios de layout.
- Automatizacion de tareas administrativas en aplicaciones web o de escritorio (cambio de vistas, formularios, navegacion) mediante el bucle de captura y accion.
- Prototipado de agentes de computer use en local: al caber en GPU de consumo, permite experimentar con el modelo sin infraestructura cloud.
- Extraccion de acciones en entornos simulados: uso en entornos de entrenamiento o evaluacion donde se requiere seleccionar una accion entre candidatas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica comprobacion documentada es cualitativa: en CPU, las builds GGUF Q4_K_M, Q6_K y Q8_0 identificaron un rectangulo verde; las builds MLX recargaron correctamente en CPU. No se cubrieron inferencia en Apple Metal, benchmarks de computer use ni cambios de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa ~3,85 GiB en disco (Q6_K + proyector F16); el uso de memoria en inferencia depende del runtime y de la longitud de contexto.
- GPU recomendadas: no documentadas especificamente; por tamano, cabe en GPU de consumo de 8 GB o mas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM (no confirmado en la documentacion).
- Opciones de despliegue: backends compatibles con GGUF y con vision de Qwen3.5 (por ejemplo llama.cpp); se requiere cargar el proyector `mmproj` F16 para entrada de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cua-s1-4b-0.2-GGUF-Q6_K | ~4,2B | 262.144 nativos (hasta 1.010.000 con YaRN) | Apache-2.0 | GGUF Q6_K en Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | 262.144 nativos | No disponible en la informacion | Hugging Face |
| cua-ai/cua-s1-4b-0.2 (original) | ~4B | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en seleccionar controles candidatos; no es un asistente generalista ni un modelo de proposito multiple.
- La aplicacion anfitriona debe numerar los controles, ejecutar la accion y refrescar los candidatos cuando cambie la interfaz.
- No hay resultados de benchmarks de computer use ni de calidad tras la cuantizacion; las comprobaciones publicadas se limitan a deteccion de un rectangulo verde en CPU.
- No se han documentado sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir.
- El software de runtime tiene sus propios terminos.
- No se ha probado inferencia en Apple Metal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q6_K
- Modelo original: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuracion del adaptador multimodal: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuracion de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Archivo GGUF y MLX: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/docs/en.md#conversion-and-checks
- README original: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/tree/8126d80c5b8870a788955afd229ea1758c3afc7d
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q6_K/blob/main/LICENSE
- Repositorio Cua-S1: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Provenance: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/provenance.json
