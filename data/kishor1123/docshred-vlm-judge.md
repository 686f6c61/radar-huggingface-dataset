# kishor1123/docshred-vlm-judge

## Resumen

DocShred VLM judge es un conjunto de adaptadores LoRA publicados por el usuario kishor1123 sobre el modelo base Qwen/Qwen3.5-2B. Su funcion no es generar texto libre, sino actuar como juez visual binario en una tarea muy concreta: recibe dos fragmentos de papel troceado mostrados en paralelo y responde si la impresion continua a traves del corte. El modelo se entrena con el dataset DocShred y se evalua dentro de un pipeline de reconstruccion de documentos en el que reordena los cinco vecinos candidatos propuestos por un modelo de vision previo.

Es relevante porque aborda un subproblema dificil dentro de la reconstruccion automatica de documentos destruidos (strip-cut, cross-cut y micro-cut): la verificacion fina de continuidad entre fragmentos adyacentes. El repositorio ocupa 0,3 GB y contiene adaptadores PEFT independientes por tipo de trituradora, con licencia Apache-2.0 heredada del modelo base. No funciona de forma autonoma: requiere un ranker visual externo y una etapa de fusion de puntuaciones.

La informacion disponible no detalla configuracion de entrenamiento, numero de tokens, datos de RLHF/DPO ni hiperparametros del LoRA, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer multimodal (Qwen3.5-2B) con adaptadores LoRA (PEFT) por tipo de trituradora |
| Parametros totales | No disponible (adaptadores LoRA; el base Qwen3.5-2B no detalla desglose en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para los adaptadores; el ranker asociado docshred-dinov3 se distribuye en cuantizacion de 4 bits dentro de la demo web |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-2B, sobre el que se han entrenado adaptadores LoRA mediante la libreria PEFT. Cada tipo de trituradora (strip, cross, micro) tiene su propio adaptador. La entrada es una imagen compuesta con dos fragmentos colocados lado a lado y la salida es una respuesta de si/no que se convierte en una puntuacion numerica; el script `vlm_judge.py` documenta el procedimiento de dibujo de los pares y la transformacion de la respuesta en score.

El entrenamiento se realiza sobre el dataset DocShred (kishor1123/DocShred). La informacion disponible no especifica numero de tokens, composicion del dataset, uso de RLHF/DPO, rango del LoRA ni numero de pasos. Las cifras de evaluacion se refieren a rankers entrenados 20.000 pasos (dinov3_b para strip y cross, convnextv2_t para micro), pero no se indica el presupuesto de entrenamiento de los adaptadores LoRA presentados en este repositorio.

## Capacidades

- Clasificacion binaria visual de continuidad de texto entre dos fragmentos de papel troceado.
- Reordenacion (re-ranking) de los cinco vecinos candidatos propuestos por un modelo de vision previo.
- Funcionamiento por separado para tres tipos de triturado: strip-cut, cross-cut y micro-cut.
- Fusion con la puntuacion del ranker mediante un parametro alfa ajustado en validacion (blend).
- No soporta generacion de texto libre, tool calling, agentes, vision general, audio ni capacidades multilingues declaradas.
- No funciona de forma autonoma: requiere un ranker externo (dinov3_b o convnextv2_t) y datos de fragmentos.

## Casos de uso

- Reconstruccion forense de documentos triturados en tinta: el judge deja verificar pares de fragmentos individuales y refinar el orden propuesto por un ranker de vision, lo que mejora la precision en tiras curvadas.
- Verificacion de continuidad en pipelines de archivo digitalizado: integrar el adaptador como etapa de re-ranking sobre los cinco vecinos candidatos, con alfa calibrado por tipo de trituradora.
- Mejora en documentos strip-cut curvados: los resultados del blend pasan de 34,4 a 37,9 en top-1, lo que lo hace util como refinamiento sobre el ranker base.
- Evaluacion de sistemas de reconstruccion: usar el judge solo como senal diagnostica (top-1 del judge en cross-cut flat right es 37,1 frente a 87,1 del ranker), comparando comportamiento segun tipo de corte.
- Experimentos academicos sobre verificacion de adyacencia: util para estudiar la aportacion marginal de un modelo tipo VLM-juez en tareas de localizacion de vecinos.
- Prototipado de demos de reconstruccion: el proyecto publica una demo web que empareja fragmentos, aunque esta usa el Shred-JEPA cuantizado (docshred-dinov3) y no estos adaptadores.
- Validacion en datos reales: hay una evaluacion sobre 100 paginas reales (S-Cdip, 2.291 tiras de oficina), donde el adaptador de strip-cut encontro el 87,0% de vecinos correctos, unio el 94,0% de tiras y restauro 51 paginas perfectamente.

## Benchmarks y rendimiento

Resultados de top-1 en porcentaje sobre paginas de test. Rankers de 20.000 pasos (dinov3_b para strip y cross, convnextv2_t para micro). Blend = puntuacion del judge + alfa * puntuacion del ranker, con alfa elegido en validacion. Cada fila cubre 200 paginas de test; en strip se evaluan las 7.117 tiras, en cross y micro 60 tiras aleatorias por pagina y lado (12.000 por fila).

| Shredder | Pieces | Side | Ranker alone | Judge alone | Blend | Alpha |
|---|---|---|---|---|---|---|
| strip | flat | right | 99,7 | 99,2 | 100,0 | 30 |
| strip | curled | right | 34,4 | 27,1 | 37,9 | 30 |
| cross | flat | right | 87,1 | 37,1 | 86,9 | 100 |
| cross | flat | below | 97,7 | 93,0 | 98,2 | 100 |
| cross | curled | right | 52,4 | 22,6 | 52,3 | 100 |
| cross | curled | below | 62,6 | 47,9 | 62,9 | 300 |
| micro | flat | right | 92,2 | 34,4 | 92,1 | 1000 |
| micro | flat | below | 96,3 | 77,6 | 96,5 | 100 |
| micro | curled | right | 76,0 | 28,1 | 76,0 | 1000 |
| micro | curled | below | 75,4 | 47,5 | 75,4 | 300 |

Nota de los autores: la primera version de la tabla (17 de diciembre de 2026) cubria solo 20 paginas en cross y micro y daba los empates a la primera opcion del ranker, lo que hacia parecer el judge mejor en tiras curvadas (28,7 en lugar de 27,1). La version actual reparte el credito cuando varios candidatos obtienen la misma puntuacion maxima.

Evaluacion en datos reales: sobre 100 paginas de S-Cdip (2.291 tiras de trituradoras de oficina, Paixao et al., 2020), con las tiras escaladas a 6 mm y todas las parejas puntuadas por pagina, el adaptador de strip-cut encontro el 87,0% de vecinos de la derecha, unio el 94,0% de las tiras correctamente y restauro 51 paginas perfectamente. Tiempo: ~36 s por pagina en una H100 compartida. No se ha probado en fragmentos reales de cross-cut ni micro-cut.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; el repo de adaptadores ocupa 0,3 GB, pero es necesario cargar el modelo base Qwen3.5-2B mas el ranker externo.
- GPU recomendadas: la evaluacion publicada usa una H100 compartida (~36 s por pagina). No hay configuracion documentada para A100, RTX 4090 u otras.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica instalacion con pip (torch, torchvision, timm, transformers, peft, safetensors, huggingface_hub, pyarrow, pillow, numpy) y ejecucion con `vlm_judge.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~36 s por pagina en H100 compartida en la evaluacion sobre datos reales; sin datos adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en tarea | Licencia |
|---|---|---|---|---|---|
| docshred-vlm-judge (Qwen3.5-2B LoRA) | Adaptador LoRA VLM | No disponible (base 2B) | No disponible | Top-1 judge: 27,1 strip curled, 37,1 cross flat right | Apache-2.0 |
| docshred-dinov3 (Shred-JEPA) | Ranker visual (timm) | No disponible | No disponible | Top-1 ranker: 99,7 strip flat right, 87,1 cross flat right | Apache-2.0 |
| docshred-convnextv2 | Ranker visual ConvNeXtV2 | No disponible | No disponible | Usado como ranker para micro-cut | Apache-2.0 |
| Qwen/Qwen3.5-2B | Modelo base multimodal | 2B (declarado por nombre) | No disponible | No aplica | Apache-2.0 |

## Limitaciones y advertencias

- Entrenado solo con trituraciones simuladas; el comportamiento en documentos reales puede degradarse (de hecho, el adaptador de strip-cut se evalua aparte sobre S-Cdip).
- No se ha probado en fragmentos reales de cross-cut ni de micro-cut.
- No funciona de forma autonoma: requiere un ranker previo y la etapa de fusion; el judge solo empeora los resultados en varias configuraciones (cross flat right 37,1 frente a 87,1 del ranker).
- El blend solo mejora claramente en strip curled (34,4 -> 37,9); en cross y micro queda a menos de medio punto del ranker.
- No probado sobre rankers entrenados durante mas pasos (los 20.000 pasos usados).
- Riesgo de alucinacion: inherente al modelo base VLM; no cuantificado en la informacion.
- Sesgos conocidos: no disponibles.
- Idiomas y contexto maximo: no disponibles.
- Licencia Apache-2.0 compatible con uso comercial, pero el modelo base Qwen3.5-2B impone sus propios terminos; la model card indica que la licencia es la misma que la del base.
- En la demo web publicada no se usan estos adaptadores, sino el Shred-JEPA cuantizado; no debe confundirse el rendimiento de la demo con el de los adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/docshred-vlm-judge
- Dataset DocShred: https://huggingface.co/datasets/kishor1123/DocShred
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Ranker docshred-dinov3: https://huggingface.co/kishor1123/docshred-dinov3
- README de Shred-JEPA cuantizado: https://huggingface.co/kishor1123/docshred-dinov3/blob/main/quantized/README.md
- Ranker docshred-convnextv2: https://huggingface.co/kishor1123/docshred-convnextv2
- Codigo, resultados y white paper: https://github.com/kishordgupta/docshred
- Demo web: https://kishordgupta.github.io/docshred/webdemo/
- Paper S-Cdip (Paixao et al., 2020): https://github.com/thiagopx/deeprec-pr20
