# hUh63/anima-28block

## Resumen

Anima 28block (r26f) es un modelo de difusion texto-a-imagen derivado de la familia Anima de Circlestone Labs, construido sobre Cosmos-Predict2-2B-Text2Image de NVIDIA. El autor, hUh63, parte del modelo base oficial `anima-base-v1.0` y aplica una fusion por aritmetica de tareas de tres microajustes comunitarios (Kirazuri v4.0, AnimaIka v4.9 y Janima), para despues comprimir la pila de bloques de 40 a 28 mediante destilacion usando el Janima completo de 40 bloques como profesor.

El objetivo declarado es reducir el coste computacional del modelo (28 bloques frente a 40, aproximadamente el 70 % de la capacidad estructural) manteniendo el comportamiento aprendido de los microajustes fusionados. El resultado se distribuye como un unico archivo `anima-28block-r26f.safetensors` de 685 tensores en BF16, pensado para sustituir directamente el archivo de difusion en ComfyUI.

Es relevante como ejemplo de tecnica de compresion de modelos generativos por fusion TIES con control de desviacion y destilacion bloque a bloque, aunque su estado de publicacion es experimental: el propio autor documenta que las dos fases de destilacion figuran como "no ejecutadas" en el informe y que la licencia del modelo profesor (Janima) prohibe derivados, lo que condiciona su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion transformer (base Cosmos-Predict2-2B-Text2Image), pila de 28 bloques |
| Parametros totales | no disponible (el modelo base Cosmos-Predict2 es de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | circlestone-labs-non-commercial-license (con restricciones adicionales por Janima) |
| Formato de pesos | safetensors (BF16, 685 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para generacion de imagenes a partir de texto, heredado de Cosmos-Predict2-2B-Text2Image y de la familia Anima. La innovacion principal no esta en la arquitectura sino en el proceso de construccion: se calculan deltas respecto al ancestro comun `anima-base-v1.0` para cada microajuste, se aplica una mascara TIES que descarta el 20 % de menor magnitud, se selecciona el signo dominante por elemento y se promedian solo los terminos coincidentes. El coeficiente lambda se ajusta de forma adaptativa por interpolacion logaritmica sobre la desviacion medida, con presupuesto fijo (0,12 en el paso A y 0,08 en el paso B).

La compresion de 40 a 28 bloques se realiza mediante un mapeo inverso (se eliminan bloques insertados y se reasignan tensores uno a uno) y una destilacion en la que el alumno aprende la transicion entre activaciones de bloques conservados, absorbiendo la contribucion de los 12 bloques eliminados mediante una solucion de rango completo con compuerta. El autor reporta tasas de coincidencia de signo TIES de 0,811 y 0,879 y proporciones de conjunto vacio de 0,195 y 0,589 en los pasos A y B. La metrica de control es el error relativo L2 de la salida de la pila de bloques, no la similitud perceptiva de las imagenes generadas.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales, en el pipeline text-to-image de ComfyUI.
- Sustitucion directa del modelo de difusion en flujos de trabajo ComfyUI existentes.
- Compatibilidad con el codificador de texto propio `qwen_3_06b_base_anima_captions.safetensors`, entrenado por el autor sobre leyendas de Anima.
- Herencia de los estilos y comportamientos de los microajustes fusionados (Kirazuri v4.0, AnimaIka v4.9 y Janima), segun el autor.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido de pipelines texto-a-imagen en ComfyUI: al ser un reemplazo directo en `models/diffusion_models/`, permite probar la variante comprimida sin reescribir el grafo de nodos.
- Experimentacion academica con fusion de modelos: sirve como caso practico de aritmetica de tareas con mascara TIES y control de desviacion para investigadores que estudien tecnicas de model merging.
- Investigacion en compresion de difusores: util para medir el impacto de reducir la profundidad de la pila de bloques (40 a 28) sobre la calidad generativa y el coste de inferencia.
- Despliegue en entornos con VRAM limitada: la reduccion de bloques disminuye el coste por paso de difusion, lo que puede facilitar la ejecucion en GPUs de gama media, aunque no se publican cifras de VRAM.
- Evaluacion comparativa de codificadores de texto: permite contrastar el codificador `qwen_3_06b_base_anima_captions` frente a alternativas en tareas de seguimiento de instrucciones visuales.
- Reproduccion de experimentos de destilacion profesor-alumno: el informe documenta el esquema de destilacion bloque a bloque, reutilizable como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de control del proceso de fusion y destilacion:

| Metrica | Paso A | Paso B |
|---|---|---|
| Lambda convergente | 0,083827 (3 intentos) | 0,57085 (3 intentos) |
| Desviacion medida / presupuesto | 0,11760 / 0,12 | 0,07435 / 0,08 |
| Coincidencia de signo TIES | 0,811 | 0,879 |
| Proporcion de conjunto vacio TIES | 0,195 | 0,589 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 81,2 GB, lo que sugiere pesos en BF16 de gran tamano, pero no se detalla el desglose.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base Cosmos-Predict2-2B sugiere que podria caber en GPUs de consumo con cuantizacion, pero no hay datos publicados para esta variante.
- Opciones de despliegue: ComfyUI (soporte nativo mediante sustitucion de archivo en `models/diffusion_models/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima 28block (r26f) | no disponible (base 2B) | no disponible | sin benchmarks publicados | no comercial (CircleStone) con restriccion adicional de Janima | Hugging Face, 1 descarga |
| Anima base v1.0 (Circlestone Labs) | no disponible | no disponible | no disponible | no comercial (CircleStone) | Hugging Face |
| Cosmos-Predict2-2B-Text2Image (NVIDIA) | 2B | no disponible | no disponible | no disponible | Hugging Face |
| Janima (40 bloques) | no disponible | no disponible | no disponible | prohibe derivados | no disponible |

## Limitaciones y advertencias

- La licencia `circlestone-labs-non-commercial-license` restringe el uso comercial del modelo y de sus derivados.
- El microajuste Janima, integrado como fuente y como profesor de destilacion, tiene `allowDerivatives=false`; el propio autor advierte de que la redistribucion publica puede requerir permiso o pasar el modelo a privado.
- El error relativo L2 reportado mide la diferencia en la salida de la pila de bloques, no la calidad perceptiva de las imagenes ni la perdida de capacidades; no debe interpretarse como una garantia de equivalencia.
- La capacidad estructural del modelo de 28 bloques es aproximadamente el 70 % del de 40 bloques, una diferencia que el autor califica de estructural.
- Las dos fases de destilacion figuran como "no ejecutadas" en el informe, lo que cuestiona que la destilacion descrita se haya aplicado realmente en esta version.
- El mapeo inverso de 40 a 28 bloques reporta `verify_ok: None`, lo que indica que la verificacion no se completo.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas soportados ni comportamiento en produccion.
- El modelo tiene un unico registro de descarga y dos likes, por lo que no cuenta con validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hUh63/anima-28block
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Modelo base Cosmos-Predict2-2B-Text2Image: https://huggingface.co/nvidia/Cosmos-Predict2-2B-Text2Image
