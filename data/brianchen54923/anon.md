# BrianChen54923/ANON

## Resumen

ANON (Asymmetric and Narrated Outward-expansion Network) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por BrianChen54923, que resuelve el problema de la reparacion de composicion fotografica mediante outpainting. El modelo recibe una fotografia mal encuadrada y devuelve, en formato JSON, la composicion objetivo, la posicion del sujeto, una justificacion textual y los porcentajes de expansion necesarios en cada uno de los cuatro lados del lienzo (superior, inferior, izquierdo y derecho). Es relevante porque separa la decision de encuadre (razonamiento multimodal) de la generacion de pixeles, delegando esta ultima a cualquier outpainter externo.

El adaptador se apoya en las capacidades de vision y lenguaje del Qwen3.5-4B, un modelo de 4 mil millones de parametros, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa solo 0,1 GB, lo que refleja que unicamente contiene los pesos LoRA y no el modelo completo. El pipeline declarado es image-text-to-text.

La propuesta es poco convencional: en lugar de generar la imagen expandida de forma end-to-end, ANON produce una decision estructurada y explicable sobre como reencuadrar, lo que permite auditar la decision y combinarla con distintos motores de outpainting. El modelo esta pensado para fotografia de aficionados y flujos de edicion asistida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3.5-4B |
| Parametros totales | no disponible (el adaptador LoRA se distribuye sobre un base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

ANON no es un modelo completo, sino un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un modelo multimodal de 4 mil millones de parametros que acepta entrada de imagen y texto. El adaptador ensena al modelo base a producir una salida JSON con cinco campos: composicion objetivo, region del sujeto, razonamiento y cuatro valores de expansion expresados como porcentaje (superior e inferior sobre la altura, izquierdo y derecho sobre el ancho, pudiendo superar el 100 %).

Segun la model card, el prompt de sistema y el de usuario se usan literalmente tanto en entrenamiento como en inferencia, con decodificacion greedy, un maximo de 400 tokens nuevos, `MAX_PIXELS=802816` y ms-swift 4.4.1 sobre la revision base `851bf6e`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion principal es el enfoque desacoplado: el modelo razona sobre el encuadre y delega la sintesis de pixeles a un outpainter externo, generando ademas un lienzo y una mascara opcionales mediante `--canvas-dir`.

## Capacidades

- Razonamiento visual sobre composicion fotografica: identifica el sujeto y su posicion en la imagen.
- Generacion de decisiones estructuradas en JSON con campos fijos y validables.
- Justificacion textual breve (2-3 frases) que nombra elementos visuales concretos de la imagen.
- Calculo de expansion asimetrica por lado, en porcentajes de alto y ancho.
- Generacion de lienzo y mascara listos para un outpainter externo.
- Capacidad de indicar la composicion objetivo (por ejemplo "DIA") o "unknown" cuando no aplica.
- Soporte multilingue: no disponible (la model card no lo declara).
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.

## Casos de uso

- Reparacion de encuadre en edicion fotografica de aficionado: el modelo analiza una foto mal encuadrada y devuelve los porcentajes de expansion por lado, que se aplican directamente sobre un outpainter como paso previo a la generacion de pixeles.
- Integracion en pipelines de outpainting existentes: la salida JSON y los ficheros de lienzo y mascara generados con `--canvas-dir` permiten encadenar ANON con cualquier motor de relleno sin reentrenar nada.
- Herramientas de edicion asistida con explicacion: el campo `reason` justifica la decision de encuadre, lo que sirve para interfaces que muestran al usuario por que se propone ampliar un lado concreto.
- Automatizacion de catalogos de imagen: procesar lotes de fotos de producto o redes sociales para normalizar composiciones antes de publicarlas, usando la salida estructurada como decision auditable.
- Investigacion en composicion visual: el modelo sirve como componente de razonamiento para experimentos que estudien reglas de composicion (por ejemplo, la regla de los tercios o composiciones diagonales) de forma medible.
- Preprocesado en sistemas de generacion aumentada: usar la decision de expansion como condicion para modelos de difusion que completen el lienzo, separando la logica de encuadre de la sintesis.
- Evaluacion de calidad de encuadre: el campo `composition` y la region del sujeto permiten clasificar fotos por tipo de composicion en herramientas de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB, pero requiere cargar el modelo base Qwen3.5-4B completo para inferencia.
- VRAM estimada: no disponible de forma oficial; para un modelo de 4B en precision completa se necesitan aproximadamente 8-10 GB, y en cuantizacion de 4 bits puede reducirse a unos 3-4 GB, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles; por tamano, una RTX 4090 o una A100 serian suficientes, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8 GB o mas, sin confirmacion oficial.
- Opciones de despliegue: el repositorio proporciona scripts propios (`scripts/setup_env.sh`, `run_demo.sh`, `python -m anon.infer`) basados en ms-swift; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANON (este) | LoRA sobre base de 4B | no disponible | Decision de encuadre y expansion para outpainting | Apache 2.0 | Hugging Face, codigo en GitHub |
| Qwen/Qwen3.5-4B | 4B | no disponible | Multimodal imagen-texto general | no disponible | Hugging Face |
| Outpainters generativos (p. ej. modelos de difusion de inpainting) | variable | no disponible | Relleno de pixeles | variable | variable |

No se dispone de datos de rendimiento comparativo entre ANON y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo decide como expandir; no genera pixeles por si mismo, por lo que la calidad final depende del outpainter externo.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: el campo `reason` puede nombrar elementos visuales inexistentes, ya que es texto generado por un modelo de 4B.
- La salida es JSON con valores numericos; sin validacion posterior puede producir porcentajes incoherentes o fuera de rango.
- Limitaciones de contexto e idioma: no disponibles; la model card no declara idiomas soportados.
- Licencia Apache 2.0, permisiva para uso comercial, aunque conviene verificar las condiciones del modelo base Qwen3.5-4B.
- El repositorio tiene muy pocas descargas (41) y ningun "like", lo que indica escasa validacion por parte de la comunidad.
- No se documentan datos de entrenamiento ni evaluacion cuantitativa, lo que dificulta estimar su robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/BrianChen54923/ANON
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.37640
- Pagina del proyecto: https://brianchen1120.github.io/project/anon/
- Codigo: https://github.com/BrianChen1120/ANON
