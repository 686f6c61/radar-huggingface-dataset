# HappyCool121/cranio-calib-onnx

## Resumen

CranioCalib ONNX es un conjunto de pesos en formato ONNX para modelos de regresión de puntos de referencia facial usados en el proyecto CranioCalib (workbench de antropometría craneofacial y calibración monótona de 96 métricas, desarrollado en el marco de NTU URECA). La arquitectura combina una MobileNetV3-Small como backbone con un cuello Lite-FPN y una cabeza DSNT (Differentiable Spatial-to-Numerical Transform) 2D, orientada a localizar puntos anatómicos en radiografías cefalométricas laterales (17 puntos) y en fotografías frontales de contorno facial (22 puntos).

Es relevante porque ofrece modelos muy ligeros (entre 4,04 y 4,25 MB por fichero ONNX) que ejecutan inferencia en CPU a latencias de entre 3,1 ms y 34,5 ms en Apple M4, con resultados de error de localización del orden del 1,3-1,5 % NME. Además, cada grafo devuelve no solo las coordenadas normalizadas de los puntos, sino también un mapa de confianza local y una probabilidad calibrada de oclusión anatómica (pelo, gorro, cuello, cuello alto, recorte), lo que habilita un flujo híbrido de refinamiento con control de calidad.

El paquete incluye cuatro modelos: dos de la generación v2 considerada por defecto (`profile_ceph_v2.onnx` y `frontal_boundary_v2.onnx`) y dos pilotos v1. No se trata de un modelo de lenguaje: no genera texto, no cambia la tarea de regresión de puntos de referencia, y no dispone de modelo de tuplas de diálogo ni de parametría de n-gramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small + Lite-FPN + cabeza 2D DSNT (regresion de puntos de referencia) |
| Parametros totales | no disponible (pesos ONNX de 4,043-4,251 MB por fichero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | ONNX (`profile_ceph_v2.onnx`, `frontal_boundary_v2.onnx`, `profile_ceph_v1.onnx`, `frontal_boundary_v1.onnx`) |

## Arquitectura y entrenamiento

Los modelos emplean un backbone MobileNetV3-Small seguido de un cuello Lite-FPN y una cabeza DSNT 2D, que estima la posición de cada punto de referencia como la esperanza espacial sobre un mapa de probabilidad. En v2, la rejilla DSNT tiene 96x96 con stride 4, lo que permite coordenadas subpíxel en el espacio normalizado [0, 1] del ROI. La entrada de los modelos v2 es de 384x384 píxeles (1x3x384x384 para el cefalométrico lateral; 2x7x384x384 con TTA especular para el contorno frontal); los pilotos v1 usan 256x256 en el cefalométrico lateral.

Cada grafo ONNX devuelve tres tensores: `coords` de forma [B, K, 2] con coordenadas normalizadas (K=17 para cefalométrico lateral, K=22 para contorno frontal), `conf` de forma [B, K] con la masa de probabilidad espacial local en una ventana 7x7 alrededor de la esperanza DSNT, y `occ_prob` de forma [B, K] con probabilidades calibradas de oclusión anatómica según una regla denominada Rule 4 (pelo, gorro, cuello, cuello alto, recorte). No se detalla en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplican, al ser un modelo de regresión).

## Capacidades

- Regresión de 17 puntos de referencia en radiografías cefalométricas laterales (modelos `profile_ceph_*`).
- Regresión de 22 puntos de referencia en el contorno facial frontal (modelos `frontal_boundary_*`).
- Estimación de confianza local por punto mediante la masa espacial 7x7 alrededor de la esperanza DSNT.
- Detección calibrada de oclusión anatómica por punto (Rule 4: pelo, gorro, cuello, cuello alto, recorte).
- Inferencia subpíxel sobre rejilla DSNT de 96x96 con stride 4 (v2).
- Soporte de TTA especular (test-time augmentation de simetría izquierda-derecha) en `frontal_boundary_v2.onnx`.
- Ejecución en CPU con latencias de milisegundos en Apple M4.
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni otras modalidades.

## Casos de uso

- Análisis cefalométrico automatizado en ortodoncía: `profile_ceph_v2.onnx` localiza 17 puntos óseos y de tejidos blandos en radiografías laterales, con un error medio reportado de 1,424 % NME en el conjunto de holdout congelado, válido para derivar mediciones angulares y lineales de forma reproducible.
- Cribado antropométrico frontal en fotografía clínica: `frontal_boundary_v2.onnx` extrae 22 puntos de contorno facial (incluidos bizigomáticos y anchura de cuello) con 1,296 % NME_bizygo y una reducción del 74,82 % de MAE en la métrica de porcentaje de anchura de cuello.
- Flujo de control de calidad con rechazo de imagen: la salida `occ_prob` permite descartar o marcar puntos afectados por pelo, gorro, cuello alto o recorte antes de calcular las 96 métricas del workbench, con una F1 de Rule-4 Occlusion de 0,869 en v2.
- Refinamiento híbrido guiado por confianza: la salida `conf` (masa 7x7) actúa como puerta para aplicar refinamiento posterior solo en puntos con confianza alta y evitar propagar error en puntos ambiguos.
- Ejecución en dispositivos sin GPU: al ser grafos ONNX de ~4 MB, pueden integrarse en aplicaciones de escritorio o portátiles (por ejemplo, en un portátil con Apple M4) con latencias de 8,0 ms (cefalométrico) y 34,5 ms (frontal con TTA), adecuadas para flujos interactivos.
- Validación de calibración monótona de métricas: el proyecto CranioCalib calibra 96 métricas antropométricas; estos modelos proporcionan la entrada de coordenadas con la precisión necesaria para comprobar la monotonicidad de dichas métricas.
- Integración en pipelines de investigación NTU URECA: los hashes SHA-256 y las cuatro variantes (v1 y v2) permiten reproducir resultados de los experimentos Run 1 y Run 3 frente a los modelos v2.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de holdout congelado (Gold Holdout):

| Modelo | Tarea | Metrica | Resultado | Latencia (M4 CPU) |
|---|---|---|---|---|
| `profile_ceph_v2.onnx` | 17 puntos cefalométrico lateral | NME_NaMe | 1,424 % (-19,00 % relativo) | 8,0 ms |
| `profile_ceph_v2.onnx` | 17 puntos cefalométrico lateral | NME gonion_side | -38,73 % | 8,0 ms |
| `frontal_boundary_v2.onnx` | 22 puntos contorno frontal | NME_bizygo | 1,296 % | 34,5 ms |
| `frontal_boundary_v2.onnx` | 22 puntos contorno frontal | MAE Neck Width % | -74,82 % | 34,5 ms |
| `frontal_boundary_v2.onnx` | Oclusion anatómica | Rule-4 Occlusion F1 | 0,869 | 34,5 ms |
| `profile_ceph_v1.onnx` | 17 puntos cefalométrico lateral | NME_NaMe | 1,471 % (-16,33 % relativo) | 3,1 ms |
| `frontal_boundary_v1.onnx` | 22 puntos contorno frontal | NME_bizygo | 1,294 % | 32,3 ms |
| `frontal_boundary_v1.onnx` | Oclusion anatómica | Rule-4 Occlusion F1 | 0,813 | 32,3 ms |

No se informan benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; los modelos están pensados para ejecución en CPU con grafos ONNX de entre 4,04 y 4,25 MB.
- GPU recomendadas: no se especifican; cualquier CPU puede ejecutarlos y son compatibles con ejecución en GPU vía ONNX Runtime si hay soporte de proveedor (CUDA, CoreML, DirectML), aunque no se reportan latencias en GPU.
- ¿Cabe en GPU de consumidor? Sí, por tamaño (pocos MB), pero no se aportan datos de rendimiento en RTX 4090, A100 o H100.
- Opciones de despliegue: ONNX Runtime (CPU y proveedores de aceleración). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión ONNX como este.
- Latencia y throughput estimados: se informa latencia en Apple M4 sin lote (8,0 ms para `profile_ceph_v2`, 34,5 ms para `frontal_boundary_v2`, 3,1 ms para `profile_ceph_v1`, 32,3 ms para `frontal_boundary_v1`). El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Entrada | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `profile_ceph_v2.onnx` (CranioCalib) | 17 puntos cefalométrico lateral | no disponible (ONNX 4,243 MB) | 1x3x384x384 | no aplica | 1,424 % NME_NaMe | MIT | Hugging Face |
| `frontal_boundary_v2.onnx` (CranioCalib) | 22 puntos contorno frontal | no disponible (ONNX 4,251 MB) | 2x7x384x384 (TTA) | no aplica | 1,296 % NME_bizygo | MIT | Hugging Face |
| `profile_ceph_v1.onnx` (CranioCalib) | 17 puntos cefalométrico lateral | no disponible (ONNX 4,043 MB) | 1x3x256x256 | no aplica | 1,471 % NME_NaMe | MIT | Hugging Face |
| `frontal_boundary_v1.onnx` (CranioCalib) | 22 puntos contorno frontal | no disponible (ONNX 4,251 MB) | 2x7x384x384 | no aplica | 1,294 % NME_bizygo | MIT | Hugging Face |

No hay modelos comparables externos documentados en la información proporcionada; no se dispone de datos de otros detectores de landmarks cefalométricos o frontales para contrastar.

## Limitaciones y advertencias

- Solo se han reportado métricas sobre el conjunto de holdout congelado del propio proyecto; no se dispone de validación externa ni de resultados en dominios distintos.
- La oclusión anatómica puede degradar la precisión en puntos cubiertos por pelo, gorro, cuello alto o recorte; la salida `occ_prob` debe usarse para gestionar esos casos.
- El modelo se limita a antropometría craneofacial y detección de contorno facial: no es un modelo de lenguaje, no genera texto ni tiene soporte de tool calling, agentes ni capacidades multilingües.
- No se indica el número de imágenes, la composición del dataset ni la distribución demográfica; existe riesgo de sesgo por procedencia, edad, etnia o calidad de las radiografías y fotos de entrenamiento.
- No se especifica compatibilidad con cuantización (int8, fp16) ni tolerancia a desplazamientos de dominio; el repo ocupa 0,0 GB según el listado, lo que sugiere que los ficheros pueden no estar todavía accesibles o no se ha registrado su tamaño real.
- La licencia es MIT, por lo que el uso comercial está permitido con atribución, pero no se dispone de garantías de robustez clínica.
- El pipeline de Hugging Face no está definido y el modelo tiene cero descargas; se trata de un paquete de pesos sin integración de alto nivel lista para usar.
- Cualquier uso en contexto clínico requiere validación local, ya que el error NME (≈1,3-1,5 %) es la única referencia y no se han reportado pruebas de calibración clínica independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HappyCool121/cranio-calib-onnx
- Repositorio del proyecto CranioCalib (NTU URECA): no disponible
- Paper o publicación asociada: no disponible
- Demo o space: no disponible
- Ficheros de pesos mencionados: `profile_ceph_v2.onnx`, `frontal_boundary_v2.onnx`, `profile_ceph_v1.onnx`, `frontal_boundary_v1.onnx` (disponibles en el repositorio de Hugging Face)
