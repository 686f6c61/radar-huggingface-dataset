# mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF

## Resumen

Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Srida-v1-Qwen4-35B-TH-Uncensored, publicado por el usuario mradermacher. Se trata de una adaptacion mediante LoRA sobre una base Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) orientado a conversacion en tailandes e ingles. La variante "Uncensored" indica que el ajuste fino ha reducido los filtros de rechazo del modelo base, lo que la hace adecuada para escenarios donde se requiere respuestas sin censura editorial.

El modelo original fue desarrollado por botnick y este repositorio contiene exclusivamente los pesos cuantizados con la tecnica imatrix de mradermacher, pensados para su uso con llama.cpp y herramientas compatibles. El tamano real de los tensores safetensors del modelo base es de 56.376.690.560 parametros, aunque la nomenclatura comercial lo denomine "35B", lo que sugiere que la cifra de 35B puede referirse a parametros activos o a una convencion del autor.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo MoE bilingue tailandes-ingles de gran tamano en hardware de consumo mediante cuantizacion agresiva (desde 25,7 GB en Q2_K hasta 35,3 GB en Q4_K_S), algo inviable con los pesos en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags del repositorio |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M, i1-Q4_K_S (imatrix); el repositorio estatico ofrece ademas Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe repositorio con cuantizaciones estaticas) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es Qwen4-35B-A3B, un transformer con arquitectura MoE, y que Srida-v1 se construye como un adaptador LoRA sobre dicha base. El repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El tag "uncensored" sugiere un ajuste orientado a eliminar rechazos, pero no se especifica la metodologia exacta.

La cuantizacion i1 de mradermacher emplea ficheros imatrix (importance matrix) generados a partir del modelo original, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas. El repositorio incluye el propio fichero imatrix (0,5 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No se documentan innovaciones arquitectonicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Razonamiento y respuesta multi-turno, segun el tag "conversational".
- Ajuste fino tipo LoRA orientado a reducir rechazos (variante uncensored).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a tailandes e ingles.
- Capacidades de vision: la model card menciona que "this is a vision model" y que los ficheros mmproj estarian en el repositorio estatico, pero no se confirma que esta variante i1 incluya proyector multimodal.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes gracias a su ajuste especifico en ese idioma, adecuado para empresas que operan en Tailandia y necesitan soporte automatizado.
- Traduccion tailandes-ingles: al estar entrenado en ambos idiomas, puede emplearse como motor de traduccion en pipelines de localizacion de contenido, aunque sin datos de benchmarks que confirmen su calidad frente a modelos dedicados.
- Generacion de contenido editorial sin filtros: la variante uncensored permite redactar ficcion, guiones o material creativo sin los rechazos habituales de los modelos alineados, util en industrias creativas.
- Investigacion sobre alineacion y censura: investigadores pueden comparar las respuestas de esta variante con las del modelo base para estudiar el efecto del ajuste LoRA sobre los rechazos.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (35,3 GB) permiten ejecutar un modelo de 56B parametros en estaciones con 48 GB de VRAM o en configuraciones con RAM del sistema y offloading parcial.
- Prototipado rapido con llama.cpp: al estar en formato GGUF, se integra en flujos de prueba con llama.cpp, Ollama u otros runners compatibles sin necesidad de infraestructura GPU dedicada.
- Procesamiento de documentos en tailandes: con contexto suficiente (no documentado), podria emplearse para resumir o extraer informacion de textos en tailandes en entornos de back-office.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead. i1-Q2_K: ~25,7 GB; i1-IQ3_M: ~28,2 GB; i1-Q4_K_S: ~35,3 GB.
- GPU recomendadas: para Q4_K_S se requiere una GPU con 48 GB de VRAM (A6000, A100 40GB no basta, L40S 48GB, RTX 6000 Ada) o repartir entre GPU y RAM del sistema. Para Q2_K puede intentarse en GPUs de 32 GB (V100 32GB, RTX 5090 si dispone de 32 GB) con offloading parcial.
- Cabe en GPU de consumo: solo con cuantizaciones muy agresivas y offloading parcial; una RTX 4090 (24 GB) no puede alojar el modelo completo ni siquiera en Q2_K, por lo que requeriria descarga a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runner compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI a traves de servidores GGUF.
- Latencia y throughput estimados: no disponibles. Al ser MoE, el throughput dependera del numero de parametros activos, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Srida-v1-Qwen4-35B-TH-Uncensored (i1-GGUF) | 56,4B totales | no disponible | Apache 2.0 | GGUF | MoE bilingue th/en, uncensored |
| Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base sin ajuste LoRA |
| Srida-v1-Qwen4-35B-TH-Uncensored (estatico) | 56,4B totales | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas sin imatrix |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El ajuste "uncensored" implica que el modelo puede generar contenido que otros modelos rechazarian; es responsabilidad del desplegador aplicar sus propias salvaguardas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas limitados a tailandes e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con documentos largos.
- El tag "vision model" de la model card es ambiguo: no se confirma que esta variante i1 incluya el proyector multimodal; habria que verificar el repositorio estatico.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen4-35B-A3B enlazada en la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El tamano real (56,4B) difiere de la denominacion comercial (35B), lo que puede llevar a subestimar los requisitos de hardware.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-GGUF
- Modelo base (adaptador LoRA): https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
