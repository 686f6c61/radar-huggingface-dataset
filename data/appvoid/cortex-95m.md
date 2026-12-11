# appvoid/cortex-95m

## Resumen

cortex-95m es un modelo de mundo (world model) discreto basado en flow matching, entrenado desde cero por el desarrollador independiente appvoid con tan solo 95 millones de parametros. Su objetivo es simular el comportamiento fisico de escenas en pixel art: dado un fotograma previo, predice la evolucion de la animacion a nivel de pixel, y de forma experimental tambien acepta instrucciones de texto para generar video (text-to-video). El autor lo presenta como el primer modelo de su tamano capaz de esta tarea y como un "GPT de primera generacion" de los modelos de mundo 2D.

La relevancia del modelo reside en su escala reducida (95.001.113 parametros exactos) combinada con un entrenamiento end-to-end a nivel de pixel, lo que lo hace viable en hardware modesto. Emplea atencion espacial auto-regresiva, flujo categorico, entrenamiento conjunto con texto y acondicionamiento de movimiento basado en JEPA. El repositorio ocupa 65,7 GB, lo que sugiere la presencia de checkpoints y datos auxiliares ademas de los pesos.

No se dispone de informacion sobre licencia, idiomas soportados ni pipeline declarado en Hugging Face. El modelo esta etiquetado como pytorch y su uso previsto es la generacion de video pixel art a resoluciones de 16x16, 32x32 y 64x64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching discreto con atencion espacial auto-regresiva, flujo categorico y acondicionamiento de movimiento basado en JEPA |
| Parametros totales | 95.001.113 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio pytorch, 65,7 GB) |

## Arquitectura y entrenamiento

cortex-95m es un modelo de mundo discreto entrenado end-to-end con flow matching. Sus componentes arquitectonicos principales son: atencion espacial auto-regresiva (spatial self-attention), flujo categorico (categorical flow), entrenamiento conjunto con texto (joint text training) y acondicionamiento de movimiento basado en JEPA (jepa-based motion conditioning). Segun el autor, estas decisiones abordan distintos problemas simultaneamente y hacen viable el entrenamiento escalable de un modelo de mundo a nivel de pixel.

El entrenamiento utilizo 2.698.368 clips de entrenamiento y 8.095.104 objetivos temporales. La perdida de entrenamiento con EMA reportada es de 0,35439. El modelo opera a tres resoluciones nativas: 16x16, 32x32 y 64x64 pixeles. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de video condicionada por imagen (image-to-video): dado un fotograma inicial, genera la continuacion de la animacion pixel art.
- Generacion de video condicionada por texto (text-to-video), marcada como experimental.
- Simulacion de comportamiento fisico basico: rebotes, caidas, propagacion de colisiones, reflexion y refraccion de rayos, movimiento de ruedas sin deslizamiento, lluvia sobre superficies.
- Generacion a tres resoluciones nativas: 16x16, 32x32 y 64x64.
- Acondicionamiento de movimiento mediante JEPA para predecir posiciones futuras a partir del movimiento observado.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multilingues.

## Casos de uso

- Prototipado de videojuegos pixel art: el modelo puede generar animaciones de sprites y objetos a partir de un fotograma inicial, acelerando la creacion de assets en 16x16 y 32x32.
- Simulacion fisica educativa: escenas como "una rueda rueda sin deslizar" o "un rayo atraviesa una losa transparente y sale paralelo" permiten ilustrar conceptos fisicos basicos de forma visual.
- Investigacion en modelos de mundo: su tamano de 95M parametros lo convierte en una base asequible para estudiar flow matching discreto y acondicionamiento JEPA en entornos academicos con recursos limitados.
- Generacion de contenido para demos tecnicas: la capacidad text-to-video experimental permite crear clips cortos a partir de descripciones textuales para presentaciones o pruebas de concepto.
- Aumento de datasets de animacion: las rollouts pueden usarse para generar variaciones sinteticas de movimiento a partir de fotogramas semilla.
- Experimentacion con fisica de particulas y colisiones: escenas como "un bloque que cae golpea bloques adyacentes y propaga una cadena" sirven para validar modelos de simulacion simplificados.

## Benchmarks y rendimiento

| Resolucion | Motion F1 | Precision de pixel en movimiento | Precision de rollout | Copia del primer fotograma |
|---|---:|---:|---:|---:|
| 16x16 | 0,9967 | 0,9867 | 0,9990 | 0,9618 |
| 32x32 | 0,7845 | 0,8213 | 0,9902 | 0,9372 |
| 64x64 | 0,6105 | 0,7291 | 0,9852 | 0,9460 |

Los datos proceden de la galeria de ejemplos del autor con semillas fijas y sin seleccion curada. No se han publicado resultados comparativos con otros modelos de mundo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 95M parametros, los pesos en precision completa ocuparian aproximadamente 380 MB (95M x 4 bytes), aunque el repositorio de 65,7 GB incluye artefactos adicionales.
- GPU recomendadas: no disponibles. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojar los pesos del modelo.
- Cabe en GPU consumer: previsiblemente si, dado el reducido numero de parametros, aunque no se confirma en la model card.
- Opciones de despliegue: el autor proporciona un script de inferencia (`inference.py`) y un notebook de entrenamiento (`notebook-for-cortex.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de mundo pixel art de ~95M parametros) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que se desconoce si permite uso comercial.
- El modelo opera exclusivamente en pixel art a resoluciones muy bajas (16x16, 32x32 y 64x64); no es adecuado para video realista ni resoluciones altas.
- La capacidad text-to-video se describe como experimental, con calidad previsiblemente inferior a la condicionada por imagen.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion en la model card.
- La precision de motion F1 cae significativamente al aumentar la resolucion (0,9967 en 16x16 frente a 0,6105 en 64x64), lo que indica degradacion del movimiento a resoluciones mayores.
- El repositorio de 65,7 GB es desproporcionado respecto al tamano del modelo; conviene revisar los artefactos antes de descargarlo.
- No se documentan garantias de robustez fisica mas alla de los ejemplos mostrados; el modelo puede producir animaciones fisicamente inconsistentes.
- Al ser un modelo de primera generacion segun su autor, cabe esperar limitaciones en generalizacion a escenas no representadas en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appvoid/cortex-95m
- Notebook de entrenamiento: https://huggingface.co/appvoid/cortex-95m/blob/main/notebook-for-cortex.py
- Codigo de inferencia: https://huggingface.co/appvoid/cortex-95m/blob/main/inference.py
- Metadatos de la galeria: https://huggingface.co/appvoid/cortex-95m/blob/main/previews/step-000224864/gallery.json
- Metricas de entrenamiento: https://huggingface.co/appvoid/cortex-95m/blob/main/metrics.jsonl
- Metadatos del checkpoint: https://huggingface.co/appvoid/cortex-95m/blob/main/latest.json
