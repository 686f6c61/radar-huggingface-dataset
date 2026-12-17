# generalinference/Clef-Flash-GGUF

## Resumen

Clef-Flash-GGUF es una cuantizacion en formato GGUF del modelo Cloudflare Clef Flash, publicada por el usuario generalinference. No es un modelo generativo al uso: se trata de un "decision model" que evalua preguntas tipadas sobre un estado y devuelve decisiones acompanadas de probabilidades, gracias a una cabeza de decision conjunta ("joint decision head") y a la plantilla SystemOne.

El modelo base, Cloudflare/clef-flash, tiene aproximadamente 9.075 millones de parametros segun los metadatos del Hub y una ventana multimodal de tipo image-text-to-text, con soporte de entrada de imagen mediante un proyector de vision separado (mmproj). Esta version cuantizada en Q4_K_M reduce el peso a un repositorio de 6,6 GB, lo que facilita su despliegue en entornos con recursos limitados.

Su relevancia actual radica en que ofrece una alternativa ligera y bajo licencia Apache 2.0 para tareas de enrutamiento y toma de decisiones estructuradas (por ejemplo, elegir entre opciones o rutas en pipelines de agentes), con soporte de cuantizacion GGUF compatible con llama.cpp y runtimes derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decision multimodal con cabeza de decision conjunta y plantilla SystemOne; arquitectura de red no detallada) |
| Parametros totales | 9.075.566.084 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo principal); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Clef-Flash-Q4_K_M.gguf y mmproj-Clef-Flash-BF16.gguf) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Cloudflare/clef-flash ni su proceso de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). Lo que si se indica es que Clef incorpora una cabeza de decision conjunta y una plantilla denominada SystemOne, y que evalua preguntas tipadas sobre un estado devolviendo decisiones con probabilidades asociadas. El pipeline declarado es image-text-to-text, lo que implica capacidad de procesar entradas de imagen junto con texto.

La cuantizacion Q4_K_M se genero con llama.cpp a partir de la conversion BF16 de ggml-org de la misma revision de Cloudflare, y tanto el archivo cuantizado como el proyector de vision BF16 fueron verificados contra los digests SHA-256 del repositorio fuente. El proyector de vision (mmproj) es necesario para runtimes que admitan entradas de imagen de Clef.

## Capacidades

- Toma de decisiones estructuradas: evalua preguntas tipadas sobre un estado y devuelve decisiones con probabilidades.
- Enrutamiento (routing) entre opciones o rutas, con la plantilla SystemOne.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), mediante el proyector de vision mmproj.
- Integracion via endpoint `POST /v1/systemone` en runtimes compatibles con Clef.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional segun los tags del Hub.
- Generacion de texto libre, codigo, matematicas o tool calling: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Enrutamiento de consultas en pipelines de agentes: el modelo puede recibir un estado y una pregunta tipada y devolver la ruta o accion mas probable con su probabilidad, integrandose en un endpoint `/v1/systemone` para decidir que herramienta o flujo activar.
- Clasificacion de tickets o solicitudes con umbral de confianza: al devolver probabilidades, permite derivar automaticamente casos de baja confianza a revision humana.
- Decisiones sobre entradas con imagen: gracias al proyector de vision, puede evaluar preguntas sobre contenido visual (por ejemplo, clasificar o enrutar imagenes) en runtimes que soporten las entradas de imagen de Clef.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (6,6 GB de repositorio) permite ejecutar el modelo en hardware modesto mediante llama.cpp y runtimes compatibles.
- Prototipado de sistemas de decision con requisitos de licencia permisiva: al estar bajo Apache 2.0, puede integrarse en productos comerciales sin restricciones copyleft.
- Verificacion de calidad en smoke tests de integracion: el autor reporta que las versiones Q4 y BF16 devolvieron las opciones esperadas en cuatro casos de prueba de enrutamiento de texto, lo que sirve como comprobacion basica de funcionamiento tras el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona que las versiones Q4 y BF16 devolvieron las opciones esperadas en cuatro casos de prueba de enrutamiento de texto, y que una evaluacion de calidad mas amplia quedo fuera de esa comprobacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, el archivo Q4_K_M del repositorio ocupa parte de los 6,6 GB totales (que incluyen tambien el proyector BF16), por lo que se espera un requisito de memoria en torno a esa cifra mas el overhead del runtime.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; por tamano de cuantizacion Q4 es plausible en GPU de consumo de gama alta, pero no hay dato oficial.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF que soporten Clef y el endpoint `POST /v1/systemone`; se requiere el archivo mmproj para entradas de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de decision multimodal en GGUF).

## Limitaciones y advertencias

- La model card indica explicitamente que fue escrita por un agente y una persona y que no esta lista para revision humana ("Not ready for a human to review").
- Es una cuantizacion Q4_K_M: puede introducir perdida de precision frente al modelo BF16 original.
- La evaluacion de calidad reportada se limita a cuatro casos de smoke test de enrutamiento de texto; no hay benchmark amplio.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- Requiere un runtime especificamente compatible con Clef y el endpoint `/v1/systemone`; no funciona como un modelo GGUF generico en cualquier runtime.
- Para entradas de imagen es necesario cargar el proyector de vision mmproj-Clef-Flash-BF16.gguf.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribucion correspondientes.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/generalinference/Clef-Flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-flash/tree/22b75507981345858dd152fbd9a6f8c0c4068b0a
- Conversion BF16 de ggml-org: https://huggingface.co/ggml-org/Clef-Flash-GGUF/tree/c3d925454595d792d5333da8b35f3c09911f7568
- llama.cpp (revision usada para cuantizar): https://github.com/ggml-org/llama.cpp/tree/26c4f74c721af944961d61e71f27a9ad41021027
