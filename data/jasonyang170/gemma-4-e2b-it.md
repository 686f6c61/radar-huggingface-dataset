# JasonYANG170/Gemma-4-E2B-it

## Resumen

Gemma-4-E2B-it es el miembro de menor tamano de la familia Gemma 4 de Google DeepMind, un modelo multimodal abierto con variante instruida (it) que procesa texto, imagen y audio como entrada y genera texto como salida. Con 2,3B de parametros efectivos y 5,1B contando las tablas de embeddings Per-Layer (PLE), 35 capas y una ventana de contexto de 128K tokens, esta disenado para ejecucion local en portatiles y dispositivos moviles.

La version analizada aqui es un espejo sin modificaciones publicado por el usuario JasonYANG170 en Hugging Face (`JasonYANG170/Gemma-4-E2B-it`), que conserva los pesos, el tokenizador y el procesador originales de `google/gemma-4-E2B-it` bajo licencia Apache 2.0. El repositorio ocupa 10,3 GB en formato safetensors con metadatos de 5.123.178.051 parametros totales, y no incorpora cuantizaciones ni ajustes propios.

Su relevancia radica en combinar razonamiento con modos de pensamiento configurables, soporte nativo de llamadas a funciones y agentes, multimodalidad extendida (incluido audio nativo en los modelos E2B, E4B y 12B) y una ventana de 128K en un tamano que cabe en hardware de consumo, lo que permite desplegar agentes multimodales en entornos sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido con atencion local por ventana deslizante e atencion global intercalada; Per-Layer Embeddings (PLE); p-RoPE en capas globales con Keys y Values unificados |
| Parametros totales | 2,3B efectivos; 5,1B con embeddings (metadatos del Hub: 5.123.178.051) |
| Parametros activos | No aplica (variante densa) |
| Longitud de contexto | 128K tokens (ventana deslizante de 512 tokens) |
| Tipos de cuantizacion | No disponibles en este repositorio (pesos sin cuantizar) |
| Idiomas soportados | Mas de 140 idiomas segun la model card upstream |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, pipeline any-to-any) |

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only con un mecanismo de atencion hibrido que intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Para reducir el consumo de memoria en contextos largos, las capas globales unifican Keys y Values y aplican Proportional RoPE (p-RoPE). La innovacion clave de la serie E es el uso de Per-Layer Embeddings (PLE): cada capa decodificadora dispone de su propia tabla de embeddings pequena por token, lo que eleva el total de parametros a 5,1B pero mantiene en 2,3B el computo efectivo, pues esas tablas solo se consultan por acceso directo.

En multimodalidad, este tamano incorpora un codificador de vision de aproximadamente 150M de parametros y un codificador de audio de aproximadamente 300M, con soporte nativo de audio exclusivo para los modelos E2B, E4B y 12B de la familia. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO), aunque la model card indica que existen variantes preentrenadas e instruidas y que todos los modelos estan disenados como razonadores con modos de pensamiento configurables.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables.
- Procesamiento multimodal de entrada: texto, imagen (con soporte de relacion de aspecto y resolucion variables), video y audio nativo.
- Generacion de codigo junto con mejoras notables reportadas en benchmarks de programacion.
- Soporte nativo de function calling y flujos agenticos autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidad multilingue en mas de 140 idiomas.
- Contexto de hasta 128K tokens para tareas de documentacion larga y dialogo multi-turno.
- Diseno optimizado para inferencia en dispositivo (moviles y portatiles).
- Etiquetas think disponibles mediante los modos de pensamiento configurables.

## Casos de uso

- Asistente local en portatil: con 2,3B parametros efectivos y 128K de contexto, el modelo puede ejecutarse en portatiles sin GPU dedicada para resumen de documentos extensos y preguntas sobre ellos sin salir del dispositivo.
- Atencion al cliente multimodal: admite texto e imagen (capturas, fotos de producto) y un rol `system` nativo para fijar politicas de la empresa, gestionando conversaciones multi-turno con historial largo.
- Agentes de automatizacion: el function calling nativo permite construir agentes que invocan APIs internas, con capacidad de planificacion multi-paso en tareas de gestion de documentos o correo.
- Transcripcion y analisis de reunion en dispositivo: el codificador de audio de ~300M parametros permite procesar entrada de audio sin infraestructura externa, combinando transcripcion y resumen en una sola pasada.
- Revision de codigo integrada en IDE: el soporte de codigo mejorado y la ventana de 128K permiten analizar ficheros y diffs completos en herramientas editor de escritorio.
- Clasificacion y extraccion sobre imagenes de documentos: con soporte de resolucion y aspecto variables, se pueden extraer campos de facturas o tickets en pipelines de back office sin servicios en la nube.
- Prototipado rapido de aplicaciones any-to-any: el pipeline `any-to-any` y la integracion directa con Transformers permiten validar flujos multimodales en un entorno de desarrollo local antes de escalar a modelos mayores de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card upstream menciona mejoras en benchmarks de codigo de forma cualitativa, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otros) en los datos proporcionados.

## Requisitos de hardware

- Inferencia en precision completa (bf16/fp16): el repositorio pesa 10,3 GB y los parametros totales ascienden a 5,1B sin cuantizar; se necesita al menos una GPU con ~12-16 GB de VRAM para cargar los pesos y algo mas para el cache KV con contextos largos.
- Con cuantizacion a 8 bits o 4 bits (no incluida en este repositorio, pero aplicable con herramientas de Transformers o llama.cpp): el modelo cabria en GPUs de consumo de 8 GB o incluso en portatiles con memoria unificada.
- GPU recomendadas: sin datos especificos de rendimiento en la informacion disponible; por tamano, GPUs consumer como RTX 4090 o RTX 3090 manejan holgadamente la carga, y el modelo tambien es apto para Apple Silicon con memoria unificada y dispositivos moviles segun la propia model card.
- Opciones de despliegue: Transformers (formato original safetensors), con conversiones posibles a GGUF para llama.cpp/Ollama y a formatos de vLLM o TGI si se dispone de soporte para la arquitectura Gemma 4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma-4-E2B-it | 2,3B efectivos (5,1B totales) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma-4-E4B-it | 4,5B efectivos (8B totales) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma-4-12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma-4-31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 |

No se dispone de datos de rendimiento comparativo (benchmarks) ni de informacion de otros modelos de terceros en la informacion proporcionada; la comparativa se limita a los miembros de la propia familia Gemma 4.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: el autor `JasonYANG170` no ha modificado pesos ni configuracion, pero no esta avalado por Google; para produccion conviene referenciar el repositorio oficial `google/gemma-4-E2B-it`.
- El repositorio no incluye pesos cuantizados; los despliegues en hardware limitado requeriran convertir los safetensors a GGUF o aplicar cuantizacion offline.
- La ventana deslizante de 512 tokens y la ventana global intercalada implican que no todo el contexto de 128K se atiende con atencion completa en cada capa; tareas que requieren razonamiento uniformemente denso sobre 128K pueden degradarse.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no se puede validar cuantitativamente su rendimiento frente a alternativas.
- Quedan sin documentar en la informacion disponibles los sesgos conocidos, la tasa de alucinacion y los limites exactos por idioma mas alla de los "mas de 140 idiomas" declarados.
- El soporte de audio es nativo solo en esta familia de tamanos (E2B, E4B, 12B); el 31B no lo incluye, lo que condiciona la portabilidad de aplicaciones de audio si se escala de tamano.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene revisar la licencia oficial de Gemma 4 en el enlace de documentacion por si existiese alguna clausula complementaria no recogida en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JasonYANG170/Gemma-4-E2B-it
- Modelo base oficial: https://huggingface.co/google/gemma-4-E2B-it (revision citada: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37)
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina del modelo en DeepMind: https://deepmind.google/models/gemma/
