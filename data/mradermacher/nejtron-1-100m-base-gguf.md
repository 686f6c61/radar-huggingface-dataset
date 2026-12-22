# mradermacher/Nejtron-1-100M-Base-GGUF

## Resumen

Nejtron-1-100M-Base-GGUF es la version cuantizada en formato GGUF del modelo base Nejtron-1-100M-Base, desarrollado originalmente por Jadro-ML y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de tipo base (no instruido ni ajustado con RLHF) con aproximadamente 105 millones de parametros, disenado y entrenado sobre el dataset TinyStories (roneneldan/TinyStories), un corpus de historias cortas y sinteticas en ingles pensado para estudiar el aprendizaje de lenguaje en modelos pequenos.

Su relevancia radica en que permite ejecutar un modelo de lenguaje completo en hardware muy modesto (incluso CPU o GPUs de gama baja), lo que lo hace util para experimentacion educativa, prototipado rapido, pruebas de pipelines de inferencia y estudios de cuantizacion. El repositorio ofrece un amplio abanico de cuantizaciones estaticas (desde Q2_K hasta f16), lo que facilita ajustar el equilibrio entre calidad y consumo de memoria.

La arquitectura declarada en las etiquetas es de tipo llama (transformer decoder-only), con licencia Apache 2.0 y soporte exclusivo del idioma ingles. Al ser un modelo base entrenado sobre TinyStories, su dominio de conocimiento esta restringido a narrativas simples y vocabulario basico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `llama`) |
| Parametros totales | 105.404.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only, segun la etiqueta `llama` presente en los metadatos del repositorio. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, cabezas o funcion de activacion. El modelo base fue entrenado por Jadro-ML sobre el dataset roneneldan/TinyStories, un corpus sintetico de historias cortas en ingles generado para estudiar el desarrollo de capacidades linguisticas en modelos de escala reducida. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; al tratarse de un modelo etiquetado como `base-model`, lo esperable es que no haya pasado por fases de alineacion.

La version publicada por mradermacher corresponde a una conversion a GGUF con cuantizaciones estaticas (el autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion). El proceso de cuantizacion incluye desde Q2_K (0.1 GB) hasta f16 (0.3 GB), pasando por Q4_K_S y Q4_K_M marcados como "fast, recommended", y Q6_K y Q8_0 marcados como de alta calidad. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, orientada a narrativas cortas y vocabulario sencillo.
- Capacidad de continuacion de texto (text completion) propia de un modelo base, no de instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Soporte multilingue limitado al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- No se documentan etiquetas think ni modos de pensamiento.

## Casos de uso

- Experimentacion educativa con modelos de lenguaje: permite entrenar, evaluar y ejecutar un modelo completo en un portatil o una CPU, lo que facilita comprender el ciclo completo de inferencia con GGUF sin necesidad de GPU dedicada.
- Pruebas de pipelines de cuantizacion: el repositorio ofrece 12 variantes de cuantizacion del mismo modelo, lo que permite comparar calidad (perplejidad) frente a tamano en un caso controlado y de bajo coste.
- Prototipado de aplicaciones de generacion de texto: util para validar integraciones con llama.cpp, Ollama o servidores compatibles con la API de OpenAI antes de escalar a modelos mayores.
- Generacion de historias cortas sinteticas: dado su entrenamiento en TinyStories, puede producir narrativas simples en ingles para pruebas de sistemas de generacion de contenido o datasets sinteticos.
- Benchmarking de infraestructura: con 105 millones de parametros y cuantizaciones de 0.1 a 0.3 GB, sirve para medir latencia y throughput de nuevos entornos de despliegue (contenedores, edge devices, Raspberry Pi) sin consumir recursos significativos.
- Investigacion sobre modelos pequenos: adecuado para estudios academicos sobre escalado, tokenizacion o comportamiento de modelos base en dominios restringidos.
- Pruebas de regresion en CI/CD: por su reducido tamano, puede incluirse en tests automatizados que verifiquen que un pipeline de inferencia GGUF funciona correctamente tras cambios de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0.1 GB (Q2_K) y 0.3 GB (f16) solo para los pesos; el consumo total dependera de la longitud de contexto y del runtime.
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer es sobradamente suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.), e incluso en GPUs integradas o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio tambien incluye la libreria `transformers` en los metadatos del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nejtron-1-100M-Base-GGUF | 105.404.160 | no disponible | en | apache-2.0 | GGUF |
| Modelos TinyStories de referencia (p. ej. variantes de 1M-33M) | no disponible | no disponible | en | no disponible | no disponible |
| Modelos base pequenos tipo GPT-2 small (124M) | ~124M | 1024 (tipico) | en | no disponible | safetensors, GGUF |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas; los modelos citados se incluyen solo como referencia de categoria y sus datos no estan verificados en esta ficha.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a prompts conversacionales ni sigue instrucciones de forma fiable; requiere prompts de continuacion.
- Entrenado exclusivamente sobre TinyStories: su vocabulario y conocimiento estan restringidos a narrativas simples en ingles; no es adecuado para tareas de conocimiento general, codigo o matematicas.
- Riesgo de alucinacion: al ser un modelo pequeno y de dominio limitado, puede generar contenido incoherente o inventado fuera de su distribucion de entrenamiento.
- Limitaciones de idioma: solo ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original (Jadro-ML/Nejtron-1-100M-Base) y del dataset TinyStories.
- Caveat de produccion: las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; para uso real se recomienda Q4_K_M o superior.
- No se documenta la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas.
- El autor de la cuantizacion advierte de que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nejtron-1-100M-Base-GGUF
- Modelo base original: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Nejtron-1-100M-Base-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
