# giaoimgiao/qwen3.8-27b-novel-lora

## Resumen

`giaoimgiao/qwen3.8-27b-novel-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.8-27B-FP8` para la generacion de novelas web en chino. El autor lo presenta como un ajuste especializado en "黄金三章" (los tres primeros capitulos), es decir, en la apertura de novelas seriales en linea: el objetivo no es solo escribir prosa correcta, sino reproducir los patrones narrativos que hacen que un lector continue leyendo (progresion lenta del protagonista, contraste de personajes, escenas de revancha o humillacion social).

El adaptador se entrena con LoRA de rango 32 y alpha 64 sobre 10 tipos de `target_modules`, a partir de un corpus de 400 novelas de listas de exito, con fragmentos de apertura de entre 3775 y 12496 caracteres y una mediana de 7041. La metodologia de datos es el punto mas distintivo: el campo `user` se construye enmascarando del texto original los patrones de trama que se quiere que el modelo aprenda, de modo que la respuesta deba regenerarlos.

El repositorio (0.5 GB) contiene dos variantes: una sin fusionar (`xunjian_v3/`) con estilo mas marcado, y una fusionada al 50 % con la version `g3z` (`xunjian_v3_merged/`) orientada a ritmo y estabilidad. Es relevante ahora porque muestra un caso de ajuste fino verticalizado por genero literario y por idioma, con una receta de datos reproducible, aunque su alcance queda restringido al chino y a un dominio muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B-FP8 |
| Parametros totales | no disponible (adaptador LoRA; repo de 0,5 GB) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en FP8 (FineGrainedFP8Config); adaptador en safetensors |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3.8-27B-FP8` mediante `PeftModel`. La configuracion LoRA indicada por el autor es r=32, alpha=64 y 10 clases de `target_modules`. El script de uso descarga el modelo base con `FineGrainedFP8Config(dequantize=True)` y `dtype="bfloat16"`, lo que implica que el base se descomprime a bf16 en memoria durante la inferencia. El autor senala que la arquitectura LoRA es identica en las dos variantes del repo, por lo que pueden montarse simultaneamente y alternarse en caliente.

El entrenamiento se hizo en tres generaciones iterativas: la primera producia relaciones entre personajes incoherentes, la segunda presentaba tramas discontinuas y la tercera (la publicada) corrige ambos problemas segun el autor. El dataset son 400 novelas de listas de exito (52 de lista masculina, 43 de lista gratuita, 38 de novedades, 35 de popularidad, 31 de lista femenina, entre otras), con un fragmento continuo de apertura por novela, sin concatenar capitulos. La distribucion cubre mas de 20 generos, con predominio de fantasia oriental (34), romance de empresa (31), historia alternativa (20) y poderes urbanos (16).

La innovacion metodologica declarada es la construccion del campo `user`: un modelo de procesamiento previo elimina del texto original los patrones que se desea ensenar (por ejemplo, desarrollo discreto del protagonista, escenas de humillacion y revancha, contraste de personajes), de forma que la respuesta del asistente deba reconstruirlos. El autor denomina a esto "concept entropy" y lo justifica frente al enfoque habitual de entrenar con la obra de un unico autor consagrado, que a su juicio hace que el modelo aprenda estilo y tecnicas de combate pero no la estructura comercial que sostiene la lectura. No se publican datos de RLHF, DPO ni numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto narrativo en chino, orientada a aperturas de novela web.
- Aprendizaje de patrones de trama de genero: progresion gradual del protagonista, contraste de personajes, escenas de confrontacion y revancha.
- Cobertura de mas de 20 generos (fantasia oriental, romance, historia, ciencia ficcion, terror, wuxia, deportes electronicos, entre otros).
- Generacion de fragmentos largos de hasta aproximadamente 1500 caracteres por llamada (mas alla aparece degradacion de atencion segun el autor).
- Compatibilidad con dos variantes de estilo seleccionables: una de estilo marcado y otra de ritmo mas estable.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card declara unicamente `zh`.

## Casos de uso

- Generacion de aperturas de novela web: el adaptador esta entrenado especificamente para producir los tres primeros capitulos con gancho, por lo que se usaria como primer paso de un pipeline de escritura asistida donde el autor aporta la premisa y el modelo redacta el arranque.
- Plataformas de escritura serializada con produccion diaria: al generar en bloques de 1500 caracteres o menos y encadenar continuaciones, encaja en flujos de publicacion por capitulos donde prima el volumen y la consistencia de genero.
- Asistencia a autores noveles en generos de nicho: la variante `xunjian_v3` sin fusionar, con estilo mas marcado, sirve para explorar voces diferenciadas en subgeneros poco representados (por ejemplo, terror, suspense o wuxia).
- Prototipado de ideas y sinopsis: dado que el modelo ha visto aperturas de 400 obras de listas de exito, puede usarse para generar variantes de arranque y comparar cual tiene mejor gancho antes de escribir el resto de la obra.
- Herramientas de analisis editorial: el adaptador puede emplearse para reescribir aperturas existentes segun los patrones aprendidos y medir la diferencia respecto al original, como apoyo a editores que evaluan manuscritos.
- Integracion en productos de escritura con IA en chino: al ser un LoRA de 0,5 GB sobre un base FP8, se puede montar y desmontar sobre el modelo base en un mismo servidor, permitiendo ofrecer un modo "novela web" junto a un modo general sin duplicar el despliegue.
- Generacion de continuaciones controladas: el autor recomienda segmentar la generacion; en un flujo de escritura por capitulos, se usaria para continuar escenas con un limite estricto de longitud por llamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye curvas de perdida (`figures/loss_curve.png` y `figures/loss_vs_prev.png`) y una comparativa cualitativa entre tres generaciones del adaptador, pero no cifras de evaluacion estandar (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El codigo de ejemplo carga el base FP8 descomprimido a bfloat16 con `device_map={"": "cuda:0"}`, lo que implica que el modelo base de 27B debe caber en una unica GPU en bf16; el adaptador anade solo unos 0,5 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el esquema de carga indicado (27B en bf16 en una sola GPU) se requiere una GPU de gran capacidad de memoria; el autor no especifica modelos concretos.
- GPU de consumo: no disponible. No se indica compatibilidad con tarjetas de gama consumer.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `FineGrainedFP8Config`, `device_map` y `PeftModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible. Como referencia estructural, el adaptador se compara con el propio base sin ajustar (`Qwen/Qwen3.8-27B-FP8`) y con sus dos variantes internas:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27b-novel-lora (`xunjian_v3_merged/`) | LoRA r=32 sobre base 27B | no disponible | no disponible (fusion 50 % con g3z) | apache-2.0 | Hugging Face |
| qwen3.8-27b-novel-lora (`xunjian_v3/`) | LoRA r=32 sobre base 27B | no disponible | no disponible (step66 sin fusionar) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 (base) | 27B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Degradacion de atencion: el autor advierte de que por encima de 1500 caracteres generados aparece con probabilidad un fenomeno de repeticion ("刷字"). Recomienda limitar la generacion a 1500 caracteres o continuar por segmentos.
- Alcance idiomatico: solo chino (`zh`). No hay evidencia de calidad en castellano ni en otros idiomas.
- Dominio muy restringido: el ajuste esta especializado en aperturas de novela web china; su uso fuera de ese genero o de ese formato puede degradar la calidad respecto al base.
- Sesgos de genero literario: el corpus proviene de listas de exito, por lo que el modelo reproduce los tropos comerciales dominantes (progresion, revancha, contraste de personajes), con el sesgo editorial que eso implica.
- Riesgo de alucinacion: no se documenta. Al ser un modelo generativo de ficcion, no debe usarse como fuente de hechos.
- Restricciones de licencia: el adaptador declara apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base `Qwen/Qwen3.8-27B-FP8`, que no se detalla en la informacion disponible.
- Trazabilidad del dataset: el autor no publica el corpus original ni las licencias de las 400 novelas empleadas, lo que supone un riesgo legal a evaluar antes de un uso comercial.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin evaluaciones independientes publicadas.
- Requisito de memoria: la carga de ejemplo descomprime el base FP8 a bf16, lo que exige bastante mas memoria que la inferencia en FP8 nativo.

## Enlaces

- Hugging Face: https://huggingface.co/giaoimgiao/qwen3.8-27b-novel-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
