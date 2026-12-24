# ExclusiveMoviesOfficial/phi-2

## Resumen

Phi-2 es un modelo de lenguajes transformer de 2.700 millones de parametros (2,78 mil millones segun los metadatos del Hub) desarrollado por Microsoft Research. Se entreno con las mismas fuentes de datos que Phi-1.5, ampliadas con textos sinteticos de NLP y webs filtradas por seguridad y valor educativo. Su objetivo es ofrecer a la comunidad investigadora un modelo pequeno y sin restricciones de uso para estudiar retos de seguridad como la toxicidad, los sesgos sociales y la controlabilidad.

El repositorio analizado, `ExclusiveMoviesOfficial/phi-2`, es una republicacion literal de los pesos de `microsoft/phi-2` en la revision `810d367871c1d460086d9f82db8696f2e0a0fcd0`, publicada por EXCLUSIVE MOVIES LTD. Segun su propia model card, los 16 archivos compartidos con el origen son identicos byte a byte (verificado por sha256 el 9 de diciembre de 2026) y nada fue entrenado, ajustado ni evaluado por esa organizacion.

Su relevancia radica en que, con solo 2.700 millones de parametros, Phi-2 alcanzo un rendimiento cercano al estado del arte entre modelos de menos de 13.000 millones en pruebas de sentido comun, comprension del lenguaje y razonamiento logico, lo que lo convierte en una opcion atractiva para inferencia en GPU de consumo y para investigacion sobre alineacion en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, segun la model card de origen) |
| Parametros totales | 2.779.683.840 (2,7 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, presumiblemente FP16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (segun el campo `license:` de la model card de origen) |
| Formato de pesos | safetensors (repositorio de 5,6 GB con shards LFS) |

## Arquitectura y entrenamiento

Phi-2 es un transformer decoder-only de 2.700 millones de parametros. Segun la model card original de Microsoft, se entreno con las mismas fuentes de datos que Phi-1.5, anadiendo una nueva fuente compuesta por textos sinteticos de NLP de diversa indole y sitios web filtrados por seguridad y valor educativo. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset.

El modelo no fue ajustado mediante RLHF (reinforcement learning from human feedback), una decision deliberada para ofrecer a la comunidad un modelo pequeno sin restricciones con el que explorar problemas de seguridad. La model card advierte de un problema conocido de desbordamiento de atencion con FP16, que puede mitigarse activando o desactivando autocast en `PhiAttention.forward()`. Se recomienda `transformers >= 4.37.0`; con versiones anteriores es necesario cargar el modelo con `trust_remote_code=True`.

## Capacidades

- Generacion de texto en ingles orientada a formatos de QA, chat y codigo.
- Razonamiento logico, sentido comun y comprension del lenguaje, con rendimiento destacado para su tamano segun la model card de origen.
- Generacion de codigo, con sesgo hacia Python (la mayoria de los datos de entrenamiento de codigo son de ese lenguaje).
- Formatos de prompt documentados: QA directo, QA con `Instruct: <prompt>\nOutput:` y formato de dialogo tipo `Alice:`/`Bob:`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.

## Casos de uso

- Generacion de codigo asistida en Python: el modelo completa funciones a partir de docstrings y comentarios, como muestra el ejemplo oficial de `print_prime(n)`, lo que lo hace util como autocompletado en editores y cuadernos.
- Prototipado rapido de asistentes conversacionales en ingles: gracias al formato de dialogo `Alice:`/`Bob:` documentado, puede emplearse para iterar en el diseno de flujos de chat antes de pasar a modelos mayores.
- Investigacion sobre seguridad y alineacion: al no tener RLHF y ser pequeno, es un banco de pruebas adecuado para estudiar reduccion de toxicidad, sesgos sociales y controlabilidad, que es precisamente el proposito declarado por Microsoft.
- Generacion de respuestas QA con formato conciso: el formato `Instruct: ... Output:` permite obtener respuestas breves para sistemas de preguntas y respuestas de dominio general.
- Educacion y tutoria en ingles: puede generar analogias y explicaciones (como el ejemplo de la analogia entre matematicas y un faro) para materiales didacticos que luego se revisan manualmente.
- Evaluacion comparativa de tecnicas de cuantizacion e inferencia: su tamano de 2,7 mil millones de parametros lo hace manejable en GPU de consumo para experimentar con FP16, cuantizacion y latencias sin infraestructura de centro de datos.
- Republicacion y archivado de pesos: el repositorio sirve como copia verificada byte a byte del modelo original, util para trazabilidad y preservacion de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de origen solo afirma cualitativamente que Phi-2 mostro un rendimiento cercano al estado del arte entre modelos de menos de 13.000 millones de parametros en pruebas de sentido comun, comprension del lenguaje y razonamiento logico, sin cifras concretas verificables en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 5,6 GB solo para los pesos (coherente con el tamano del repositorio), mas memoria para la cache KV durante la generacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en FP16 (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores); con cuantizacion de 4 bits cabe incluso en tarjetas de 6 GB, aunque los tipos de cuantizacion concretos no estan documentados en la informacion disponible.
- GPU recomendadas para produccion: A100, H100 o L4 para servir a varios usuarios concurrentes; RTX 4090 para desarrollo e inferencia local de alta velocidad.
- Opciones de despliegue: la model card documenta `transformers >= 4.37.0` con `AutoModelForCausalLM`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, aunque el formato safetensors es compatible con los runners basados en transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Advertencia tecnica: activar o desactivar autocast en `PhiAttention.forward()` para evitar el desbordamiento de atencion en FP16 documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-2 (este repositorio) | 2,7 mil millones | no disponible | Cercano al SOTA entre modelos de menos de 13 mil millones segun la model card de origen (sin cifras) | MIT | Hugging Face, copia verificada de `microsoft/phi-2` |
| Phi-1.5 (mencionado en la model card) | no disponible | no disponible | Fuente de datos de entrenamiento de Phi-2 | no disponible | Hugging Face (`microsoft/phi-1.5`) |
| Modelos de menos de 13 mil millones | no disponible | no disponible | Referencia comparativa citada por la model card de origen | no disponible | no disponible |

No se dispone de datos numericos de modelos comparables en la informacion proporcionada; la unica comparacion disponible es la afirmacion cualitativa de la model card de origen frente a modelos de menos de 13.000 millones de parametros.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede generar codigo y afirmaciones incorrectas; los resultados deben tratarse como sugerencias o puntos de partida, no como soluciones definitivas.
- Alcance limitado del codigo: la mayoria de los datos de entrenamiento de codigo son de Python, por lo que el rendimiento en otros lenguajes puede ser inferior.
- Sin evaluacion para produccion: la model card indica que la adopcion directa en tareas de produccion sin evaluacion previa queda fuera del alcance del proyecto y que el modelo no se ha probado para garantizar un rendimiento adecuado en aplicaciones de produccion.
- Sin RLHF: la ausencia de ajuste con retroalimentacion humana implica que la toxicidad, los sesgos y la controlabilidad no estan mitigados por defecto; es un modelo pensado para investigacion sobre esos problemas.
- Idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Problema de atencion en FP16: desbordamiento de atencion conocido que requiere ajustar autocast en `PhiAttention.forward()`.
- Compatibilidad de `transformers`: con versiones anteriores a 4.37.0 es necesario `trust_remote_code=True`.
- Licencia: el campo del repositorio declara MIT, pero la model card enlaza la licencia del repositorio original de Microsoft; conviene verificar los terminos exactos en `microsoft/phi-2` antes de un uso comercial.
- Este repositorio es una republicacion de terceros: no fue entrenado, ajustado ni evaluado por EXCLUSIVE MOVIES LTD.; las afirmaciones de entrenamiento y rendimiento son de los autores originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/phi-2
- Repositorio original: https://huggingface.co/microsoft/phi-2
- Revision de origen de los pesos: 810d367871c1d460086d9f82db8696f2e0a0fcd0
- Licencia enlazada por la model card: https://huggingface.co/microsoft/phi-2/resolve/main/LICENSE
- Informe de procedencia archivo por archivo: https://huggingface.co/ExclusiveMoviesOfficial/phi-2/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Modelo predecesor: https://huggingface.co/microsoft/phi-1.5
- Codigo de `PhiAttention.forward()` en transformers: https://github.com/huggingface/transformers/blob/main/src/transformers/models/phi/modeling_phi.py#L306
