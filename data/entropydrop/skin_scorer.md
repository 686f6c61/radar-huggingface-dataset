# EntropyDrop/skin_scorer

## Resumen

Skin Scorer 3.1 es un modelo de evaluacion de calidad de texturas de skins de Minecraft Classic (UV de 64 × 64) desarrollado por EntropyDrop. No es un modelo generativo: es un sistema de puntuacion y ranking que ordena texturas acabadas para revision humana, orientado a flujos de generacion de skins con revisores automaticos locales. Se publica como repositorio PyTorch con pesos en safetensors y licencia AGPL-3.0.

El sistema combina cabezales propios de puntuacion (v3) con un extractor visual externo fijado a una revision concreta de SigLIP 2 B/16-224. La inferencia es completamente local: no requiere fotos, cuentas, prompts ni servicios alojados. El modelo solo observa la UV final, por lo que no puede verificar si una skin se parece a una imagen de referencia ni inferir porcentajes reales de satisfaccion.

La version 3.1 se distribuye junto a la version 2.2 Lite (sin backbone visual externo, ejecutable en CPU) y la variante Full (comparativa de candidatos de un mismo personaje con DINOv2 ViT-L/14 y SigLIP 2). El tamano del repositorio es de 0.0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezales de puntuacion propios sobre caracteristicas de SigLIP 2 B/16-224 (v3); variante Full anade DINOv2 ViT-L/14 con 4 register tokens |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen 64 × 64, cuatro vistas fijas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repositorio PyTorch; pesos no incluidos en el wheel) |

## Arquitectura y entrenamiento

El pipeline v3 procesa la textura UV de 64 × 64 mediante cuatro vistas fijas y un backbone SigLIP 2 B/16-224 anclado a la revision `75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2`. Sobre esas caracteristicas se aplican cabezales propios que producen `score_ddj` (orientado a detectar defectos en feedback historico), `score_v3` (medida de pixel art y riesgo estructural) y `feedback_index`. El score DDJ toma el minimo entre la tendencia de feedback y la puntuacion de oficio, con `craft_cap_active` indicando si la segunda limita el resultado. No se usa DINOv2 en v3. La variante Full emplea DINOv2 ViT-L/14 (con register tokens) y SigLIP 2, y dispone de mapeo de camara generico, datos de calibracion y tres redes de puntuacion v2.1.

En CUDA la reproduccion usa BF16 con lotes fijos de 128 vistas; en CPU se usa FP32, con diferencias menores en tiempos y puntuaciones. Los datos de entrenamiento no se detallan en la informacion disponible. La model card reporta evaluacion sobre 597 muestras historicas con feedback unidireccional: al revisar las 119 con peor puntuacion DDJ se detectaron 70 con feedback defectuoso, frente a 52 con la puntuacion de oficio; 49 muestras con buen feedback entraron tambien en la cola DDJ y 195 defectuosas no entraron. En 72 grupos de regresion con reparacion manual, el ranking de mismo personaje acerto en primera posicion en 52 casos con Full, 47 con Lite y 46 con la version anterior. En 88 grupos de candidatos sin reparacion (5 por grupo), Full y Lite acertaron en 29 grupos cada uno frente a 23 de la version anterior.

## Capacidades

- Puntuacion de calidad de texturas UV de skins Minecraft Classic de 64 × 64 (0 a 100), con desglose en ejes: estructura, integridad, nitidez, detalle de fabricacion y reconocibilidad.
- Ranking de candidatos de un mismo personaje (`--compare`) y seleccion de muestras entre personajes distintos (`--domain mc`).
- Deteccion de posiciones de capa externa a revisar (`add_outer`, `remove_outer`) mediante el campo `review`.
- Revision por lotes recursiva sobre directorios de UV, con salida JSONL y generacion de colas CSV de revision humana por porcentaje.
- Revision HTML local con rotacion sincronizada, vista trasera, activacion/desactivacion de capa externa y marcado de puntos sospechosos.
- Modo Lite sin backbone visual externo, ejecutable solo en CPU.
- Modo Full con comparativa de candidatos del mismo personaje usando DINOv2 ViT-L/14 y SigLIP 2.
- Inferencia 100 % local; no envia UV a servicios externos.
- Soporte de idiomas zh y en en la documentacion.

## Casos de uso

- Revision de resultados de generacion DDJ: ejecutar `python -m skinscore.v3 --domain ddj` sobre el directorio de UV generados y ordenar por `score_ddj` de menor a mayor para priorizar la revision humana, manteniendo una fraccion de muestreo aleatorio.
- Seleccion de material entre personajes distintos: usar `--domain mc` para ordenar por `score_v3` dentro de un mismo estilo, aplicando deduplicacion por familia y preservando diversidad.
- Eleccion entre variantes de un mismo personaje: emplear la variante Full con `--compare` para obtener un ranking relativo de candidatos del mismo personaje como apoyo a la decision manual.
- Control de calidad en CPU sin backbone externo: usar la entrada Lite (`python -m skinscore`) en entornos sin GPU para obtener una comprobacion rapida de la capa externa y un informe HTML local.
- Revision por lotes en pipelines de generacion: procesar directorios recursivos con salida JSONL, revisar lineas con `error` y generar colas CSV de revision humana al 20 % con `skinscore.v3.queue`.
- Inspeccion de defectos de capa externa: interpretar el campo `review` para localizar huecos (`add_outer`) o celdas sobrantes (`remove_outer`) en coordenadas UV con origen en la esquina superior izquierda.
- Auditoria offline de datasets de skins: ejecutar el scoring en local con `--siglip-dir` apuntando a una copia fijada de SigLIP 2, sin dependencia de servicios alojados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de evaluacion propios reportados en la model card son:

| Evaluacion | Resultado |
|---|---|
| Revision de las 119 peores muestras DDJ de 597 historicas (defectuosas detectadas) | 70 con score DDJ, 52 con score de oficio |
| Muestras con buen feedback incluidas en cola DDJ | 49 |
| Muestras defectuosas no incluidas en cola DDJ | 195 |
| Ranking de mismo personaje, 72 grupos con reparacion manual (acierto en primera posicion) | Full 52, Lite 47, version anterior 46 |
| Ranking de mismo personaje, 88 grupos sin reparacion, 5 candidatos (acierto en primera posicion) | Full 29, Lite 29, version anterior 23 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pipeline v3 carga SigLIP 2 B/16-224 mas los cabezales propios, y la variante Full anade DINOv2 ViT-L/14 (con register tokens), lo que incrementa la huella de memoria.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona CUDA con BF16 y lotes fijos de 128 vistas para reproduccion.
- Ejecucion en CPU: soportada con `--device cpu` en FP32; la variante Lite esta pensada para CPU sin backbone visual externo. El CLI usa tres hilos de CPU por defecto.
- Opciones de despliegue: ejecucion local via `python -m skinscore.v3`, `python -m skinscore` y el paquete instalable `skin-score`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que los tiempos y puntuaciones pueden variar ligeramente entre CUDA (BF16) y CPU (FP32).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de evaluacion de calidad de texturas de skins de Minecraft.

## Limitaciones y advertencias

- El modelo solo ve la UV final: no puede verificar si una skin reproduce una imagen de referencia ni inferir porcentajes reales de satisfaccion.
- El score 0-100 no es una probabilidad de aprobacion; 50 no es umbral de validez ni 80 implica un 80 % de exito.
- Los umbrales de seleccion de MC no deben aplicarse al score DDJ; el ranking DDJ pierde correlacion con etiquetas debiles de oficio al usarse para seleccionar material entre personajes.
- Los campos `axes`, `contributions` y `review` son senales del modelo, no puntuaciones humanas; `review` no esta calibrado como probabilidad y devuelve posiciones destacadas incluso sin fallos claros.
- Los avisos de textura atipica (`atypical_texture`) pueden penalizar disenos deliberadamente minimalistas o abstractos, que requieren juicio humano.
- Entradas requeridas: PNG de 64 × 64 de un solo fotograma con canal alfa, brazos Classic de cuatro pixeles, capa interna completamente opaca y alfa externo solo 0 o 255; no admite Slim, 64 × 32 ni degradados de transparencia.
- El modo v3 exige una copia fijada de SigLIP 2 B/16-224; Full requiere DINOv2 ViT-L/14 con register tokens y SigLIP 2 completos, con variables de entorno concretas.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y redistribucion; debe revisarse antes de uso comercial.
- El repositorio no incluye los pesos en el wheel de Python; hay que descargar los ficheros LFS y pasar `--weights`.
- Los pesos se actualizaron el 2026-12-22 y el repositorio figura con 0 descargas y 0 likes; no hay evidencia de adopcion externa.
- El informe HTML local contiene las skins de entrada, por lo que debe mantenerse en local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EntropyDrop/skin_scorer
- SigLIP 2 B/16-224 (revision fijada): https://huggingface.co/google/siglip2-base-patch16-224/tree/75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2
- DINOv2 (repositorio): https://github.com/facebookresearch/dinov2
- Documentacion de entrenamiento y validacion v3/v3.1: V3.md (referenciado en la model card)
- Resultados y casos de fallo: RESULTS.md (referenciado en la model card)
- Proceso de entrenamiento y datos: TRAINING.md (referenciado en la model card)
