# dy12021/Clinamen-9B-LoRA

## Resumen

Clinamen 3.0 · LoRA es un conjunto de adaptadores PEFT de bajo rango (LoRA) publicado por el usuario dy12021 sobre el modelo Qwen3.5-9B de Alibaba. No es un modelo completo, sino una coleccion de 19 adaptadores de texto y 3 cabezas visuales de preferencia de rango bajo que se montan sobre dos variantes del modelo base: `unsloth/Qwen3.5-9B-Base` (modelo de continuacion de texto) y `Qwen/Qwen3.5-9B` (version instruida). La propuesta es un flujo de trabajo creativo en chino para direccion artistica, diseno de planos y generacion de prompts para animacion por codigo ("code2video").

El adaptador de la raiz (v1) convierte una "senal" o idea inicial en asociaciones practicas y lineas de direccion de arte en texto chino; el resto de adaptadores cubren etapas posteriores como la destilacion de impresiones sensoriales, la asignacion de estilo por plano, el mapeo de acciones a curvas de control y la revision de planes. Las cabezas visuales (`visual/eye02`, `visual/eye01`, `visual/eye02-r8`) puntuan imagenes o fotogramas renderizados para comparar variantes del mismo tema, pero no generan ni renderizan multimedia.

El proyecto es de caracter experimental y de investigacion: el repositorio pesa 0,3 GB, registra 20 descargas y no declara licencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las unicas metricas son las de las cabezas visuales entrenadas sobre datos de feedback humano de Rapidata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-9B, transformer causal con decoder de texto; cabezas visuales de preferencia de bajo rango con codificador visual de la version instruida |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-9B tiene 9.000 millones (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA se publican en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA); la cabezas visuales usan lector propio de Clinamen |

## Arquitectura y entrenamiento

Clinamen no entrena un modelo desde cero: publica adaptadores LoRA de rango 8 (rango 4 en `visual/eye02`) sobre dos variantes del modelo Qwen3.5-9B. Las 19 adaptaciones de texto se organizan en etapas encadenadas con propositos diferenciados: la raiz (v1, 18,16 MB) opera sobre el modelo Base para extraer senales de todo el vocabulario y proponer asociaciones creativas; `adapters/impression02`, `art` y `frame` operan sobre la version instruida para destilar la senal en tacto, ritmo y color, asignar estilos por plano y dirigir la direccion artistica; `adapters/bind` asocia acciones con curvas de control de imagen; y `adapters/prompt` y `review` generan y revisan planes ejecutables para video, desarrollo interactivo y animacion por codigo. Cada adaptador debe cargarse por separado sobre la variante de base indicada en el manifiesto `adapters.json`; el autor advierte explicitamente de que no deben fusionarse sobre un mismo modelo base.

El entrenamiento de las cabezas visuales se realizo sobre 14.215 pares de comparacion derivados de un subconjunto filtrado, escalado, deduplicado y agrupado por texto del dataset *Text-to-SVG Human Feedback Benchmark* de Rapidata (CC BY 4.0), con una evaluacion externa no usada para seleccion de epocas sobre *2k Ranked Images* (Apache 2.0). La seleccion de la configuracion de 64 dimensiones y rango 4 de `eye02` se hizo segun la entropia cruzada de validacion. No se documentan el numero de tokens de entrenamiento, la composicion del dataset de texto, ni si se emplearon RLHF o DPO en las adaptaciones textuales. El directorio `archive/` contiene pesos de experimentos antiguos y pruebas de humo que solo tienen valor de reproduccion.

## Capacidades

- Generacion de texto en chino orientada a escritura creativa y direccion de arte.
- Extraccion de senales y asociaciones creativas a partir de una idea o tema, con propuestas concretas de aplicacion.
- Destilacion de impresiones en dos pasos: primero tacto, ritmo y color; despues transferencia a un estilo o metodo de pintura.
- Asignacion de estilo por plano y direccion artistica de la imagen completa.
- Mapeo de acciones de la imagen a curvas de control de animacion.
- Generacion de planes ejecutables para video, desarrollo web interactivo y animacion por codigo (`code2video`).
- Revision de planes textuales intercambiando el orden de generacion.
- Puntuacion comparativa de imagenes y fotogramas renderizados por parte de las cabezas visuales (maximo 9 fotogramas por video).
- Soporte de tool calling o function calling: no disponible en la documentacion.
- Capacidades de agentes y razonamiento multipaso: uso previsto dentro de un flujo de agentes (Clinamen como "skill"), pero sin soporte de tool calling documentado.
- Capacidades multilingues: solo chino declarado.
- Capacidades especiales: etiquetas think no mencionadas en la model card; no hay modo de pensamiento documentado.

## Casos de uso

- Direccion de arte para ilustracion editorial: el adaptador raiz convierte una premisa en atributos visuales concretos (por ejemplo, "bordes escalonados de laminas de roca") y `art`/`frame` los traducen en instrucciones de estilo por plano.
- Generacion de prompts para animacion por codigo: `prompt` escribe planes ejecutables para animaciones generadas por codigo y `review` revisa el resultado intercambiando el orden de generacion, lo que permite disponer de dos versiones escritas a comparar antes de renderizar.
- Diseno de guiones visuales para video: `impression02` destila sensaciones (tacto, ritmo, luz) a partir de una idea y `frame` da la direccion artistica del plano completo, delegando el renderizado en un artista o herramienta externa.
- Control de animacion mediante curvas: `bind` traduce una accion descrita a una curva de variacion de la imagen, util para herramientas de animacion que ya dispongan de un interpretador de curvas.
- Seleccion de variantes renderizadas: `eye02` compara hasta 9 fotogramas por video o una imagen por candidato y produce un ranking relativo para el mismo texto, util en pipelines donde un renderizador genera varias propuestas por prompt.
- Prototipado de interfaz interactiva con animacion: `prompt` puede escribir el plan de un desarrollo web interactivo con animaciones, que un desarrollador o agente implementa despues.
- Reproduccion y auditoria de experimentos: los pesos de `archive/` permiten replicar rondas de entrenamiento y validar pipelines de formacion o reanudacion, sin uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas corresponden a las cabezas visuales de preferencia:

| Cabeza visual | Conjunto | Acuerdo con preferencia humana |
|---|---|---|
| eye02 (64 dims, rango 4) | Prueba de nuevos textos (17 textos) | 68,75% |
| eye02 (64 dims, rango 4) | Escenas apartadas (17 textos) | 70,20% |
| eye02-r8 (rango 8, mismo dato) | Prueba de nuevos textos | 69,36% |
| eye02-r8 (rango 8, mismo dato) | Escenas apartadas | 71,18% |

El autor advierte de que estos resultados no demuestran que la cabeza de menor rango sea mas precisa ni que el juicio estetico sea fiable en todos los escenarios de video.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Depende del modelo base de 9.000 millones de parametros sobre el que se monta el adaptador; orientativamente, en FP16 el base ocupa unos 18 GB y en cuantizacion de 4 bits, unos 5-6 GB (estimacion general para un transformer de 9B, no publicada por el autor).
- GPU recomendadas: no disponibles en la documentacion; el modelo base es compatible con GPU de 24 GB (RTX 4090, A5000) en cuantizacion de 4 bits y con A100/H100 para cargas mayores.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano del base seria posible en RTX 4090 con cuantizacion.
- Opciones de despliegue: PEFT con `transformers` sobre `Qwen3_5ForCausalLM` para el adaptador raiz; los adaptadores de subdirectorio usan `Qwen/Qwen3.5-9B`; las cabezas visuales requieren el lector propio de Clinamen, no PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Clinamen-9B-LoRA | LoRA sobre Qwen3.5-9B | 9B base + adaptadores LoRA | No disponible | Sin benchmarks estandar; 68,75-70,20% de acuerdo en preferencia visual | No disponible | Hugging Face y ModelScope |
| Qwen/Qwen3.5-9B | Modelo base instruido | 9B | No disponible | No disponible | No disponible | Hugging Face |
| unsloth/Qwen3.5-9B-Base | Modelo base de continuacion | 9B | No disponible | No disponible | No disponible | Hugging Face y ModelScope |
| Otros LoRA creativos sobre Qwen3.5-9B | Adaptadores comunitarios | 9B base + LoRA | No disponible | No disponible | No disponible | No disponible |

Los modelos base comparten tamano y origen con Clinamen, por lo que la comparativa significativa es frente a adaptadores equivalentes sobre el mismo base. No se han identificado en la informacion disponible otros adaptadores comparables con datos publicados.

## Limitaciones y advertencias

- Proyecto experimental de investigacion: 20 descargas, 0 likes y sin licencia declarada; el uso comercial no esta autorizado de forma explicita.
- Cada adaptador esta ligado a una variante concreta del modelo base (`Base` o instruida) y no deben fusionarse todos en un mismo base; cargar un adaptador con el base equivocado provoca errores de rutas de modulos en PEFT.
- Solo soporta chino; el contenido en otros idiomas no esta garantizado.
- Las salidas son texto; el modelo no genera, renderiza ni evalua narrativa y movimiento continuo por si mismo. El autor indica que los elementos originales pueden reaparecer indirectamente por asociacion y que es necesaria revision humana de las imagenes antes del render final.
- Las cabezas visuales solo ofrecen un ranking relativo para variantes del mismo prompt y no pueden evaluar narrativa ni accion continua; sus resultados se basan en 17 textos independientes por conjunto de prueba, muestra insuficiente para conclusiones generales.
- Riesgo de alucinacion en las asociaciones creativas y en los planes ejecutables sin validacion externa.
- Sesgos conocidos: no documentados.
- Las cabezas visuales emplean datasets de terceros (Rapidata) que no se redistribuyen; el modelo base tampoco se incluye en el repositorio y debe descargarse aparte.
- Los pesos de `archive/` (incluidas pruebas de humo) son solo para reproduccion y no deben usarse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dy12021/Clinamen-9B-LoRA
- Modelo en ModelScope: https://modelscope.cn/models/dy12021/Clinamen-9B-LoRA
- Repositorio GitHub: https://github.com/dy12021/clinamen
- Guia de uso: https://github.com/dy12021/clinamen/blob/main/USAGE.md
- Modelo base instruido: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base de continuacion: https://huggingface.co/unsloth/Qwen3.5-9B-Base
- Revision fijada del base: https://huggingface.co/unsloth/Qwen3.5-9B-Base/tree/641267280e8641ddcc70365a45b702d8396a37bf
- Dataset de evaluacion visual: https://huggingface.co/datasets/Rapidata/text-to-svg-human-feedback-benchmark
- Dataset de evaluacion externa: https://huggingface.co/datasets/Rapidata/2k-ranked-images-open-image-preferences-v1
