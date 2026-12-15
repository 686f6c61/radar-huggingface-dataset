# Nathan226/federated-csi-feedback

## Resumen

Federated CSI Feedback es un conjunto de cuatro checkpoints de CsiNet, un autoencoder de compresion de matrices de canal MIMO, publicado por Nathan226 (W. N. Kabore) bajo licencia MIT. El modelo resuelve el problema del CSI feedback en sistemas massive MIMO: comprimir una matriz de canal de 16x16 (2x16x16 en valores reales, 512 elementos) a un codeword de 64 valores (ratio de compresion 0,125) y reconstruirla en el lado de la estacion base. Es relevante en el contexto de AI-RAN y 6G, donde la retroalimentacion de CSI por el enlace ascendente consume recursos radio significativos.

Los cuatro checkpoints corresponden a cuatro regimenes de entrenamiento: centralizado, federado IID, federado no-IID y local. Se distribuyen como archivos PyTorch `.pt` con pesos y configuracion del modelo, y el proyecto ofrece exportacion a ONNX (opset 17) con el encoder y el decoder separados, de modo que el terminal ejecuta solo el encoder y transmite unicamente el codeword. No es un modelo de lenguaje: es un modelo de extraccion de caracteristicas y reconstruccion especifico de dominio, orientado a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder CsiNet (encoder y decoder convolucionales para matrices de canal MIMO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 2x16x16) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch; exportacion ONNX opset 17) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (state_dict + model_config); exportacion ONNX opset 17 |

## Arquitectura y entrenamiento

CsiNet es un autoencoder disenado para comprimir y reconstruir matrices de canal MIMO. La entrada es una matriz de 16x16 con dos componentes reales (2x16x16 = 512 valores), que se comprime a un codeword de 64 valores y se reconstruye en la salida. El ratio de compresion es fijo en 64/512, sin adaptacion de tasa. El proyecto incluye cuatro checkpoints entrenados bajo regimenes distintos: centralizado, federado IID, federado no-IID y local.

El entrenamiento federado usa 5 clientes, 300 muestras por cliente, 25 rondas con 2 epocas locales por ronda y learning rate 1e-3, con semilla 42. Los canales son sinteticos, generados con el modelo clustered-delay-line propio del proyecto en cinco escenarios, no mediciones reales ni un canal 3GPP estandarizado. Los checkpoints publicados son de demostracion y comparten una unica semilla y una configuracion sin ajustar; la comparacion justa del proyecto, con ajuste por brazo sobre un split de validacion, se documenta en `results/FAIR_COMPARISON.md` del repositorio de GitHub.

## Capacidades

- Compresion de matrices de canal MIMO 16x16 (2x16x16 real) a codewords de 64 valores con ratio 0,125.
- Reconstruccion de la matriz de canal a partir del codeword (decoder).
- Extraccion de caracteristicas del canal (pipeline declarado: feature-extraction).
- Exportacion a ONNX opset 17 con encoder y decoder separados para despliegue en terminal y estacion base.
- Entrenamiento federado con particiones IID y no-IID.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni agentes: es un modelo de dominio especifico para CSI feedback.

## Casos de uso

- Retroalimentacion de CSI en enlaces massive MIMO: el terminal ejecuta el encoder sobre la matriz de canal estimada y transmite un codeword de 64 valores en lugar de 512, reduciendo la sobrecarga del enlace ascendente en un factor de 8.
- AI-RAN y 6G: integracion del encoder/decoder en pipelines de estacion base para evaluar esquemas de compresion aprendida frente a cuantizacion clasica en escenarios de investigacion.
- Aprendizaje federado en redes: los cuatro checkpoints permiten reproducir y comparar regimenes centralizado, federado IID, federado no-IID y local con los mismos datos y configuracion.
- Investigacion academica en compresion de canal: punto de partida para experimentar con arquitecturas CsiNet, funciones de perdida (NMSE, similitud coseno) y modelos de canal sinteticos.
- Despliegue en navegador o edge: la exportacion ONNX con encoder y decoder separados permite ejecutar el encoder en el terminal y verificar la equivalencia numerica con PyTorch (diferencia absoluta ~1e-6 en tensores de rango 0,85; 80 pasadas de encode+decode coinciden a 3,7e-07 en la demo web).
- Evaluacion de privacidad y no-IID: el checkpoint federado no-IID permite estudiar el impacto de particiones heterogeneas entre clientes en la calidad de reconstruccion del canal.

## Benchmarks y rendimiento

Metricas por checkpoint publicadas en la model card (semilla 42, 5 clientes, 300 muestras por cliente, 25 rondas x 2 epocas locales, lr 1e-3):

| Checkpoint | Regimen | NMSE (dB) | Similitud coseno |
|---|---|---:|---:|
| `centralised.pt` | centralizado | -2,605 | 0,6455 |
| `federated-iid.pt` | federado IID | -2,648 | 0,6495 |
| `federated-noniid.pt` | federado no-IID | -2,742 | 0,6572 |
| `local.pt` | local | -0,650 | 0,3731 |

Advertencia del autor: estos checkpoints son de demostracion y no constituyen un ranking. Comparten una unica semilla y una configuracion sin ajustar; en la comparacion justa del proyecto (con ajuste por brazo sobre validacion), el regimen centralizado lidera por 0,544 dB con IC del 95 % [-0,720, -0,307] sobre cuatro semillas de evaluacion. La unica brecha robusta es la del brazo local, aproximadamente 1,9 dB por detras, porque cada cliente entrena solo con un escenario y nunca ve los demas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo opera sobre entradas de 2x16x16 y codewords de 64 valores, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; el ejemplo de la model card carga los pesos en CPU (`map_location="cpu"`).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamano de la entrada y del codeword; no se publican cifras de latencia.
- Opciones de despliegue: PyTorch (`torch.load` + `CsiNet`), exportacion ONNX opset 17 con encoder y decoder separados, y demo en navegador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Federated CSI Feedback (CsiNet) | no disponible | 2x16x16, codeword 64 | NMSE -2,605 a -2,742 dB (federado/centralizado); -0,650 dB (local) | MIT | Hugging Face + GitHub |
| CsiNet original (Wen et al.) | no disponible | matriz MIMO, tasa variable | no disponible en esta ficha | no disponible | paper original |
| Cuantizacion clasica de CSI (p. ej. codebooks 3GPP) | no aplica | matriz MIMO | no disponible en esta ficha | estandar | especificaciones 3GPP |

No se dispone de datos comparativos homogeneos con otros modelos de compresion de CSI en la informacion proporcionada.

## Limitaciones y advertencias

- Canales sinteticos generados con el modelo clustered-delay-line del proyecto en cinco escenarios; no son mediciones reales ni un canal 3GPP estandarizado.
- Una unica semilla (42): las metricas por checkpoint son numeros especificos del entorno y no deben interpretarse como ranking.
- Ratio de compresion fijo en 64/512; no hay adaptacion de tasa.
- Los checkpoints son de demostracion, con configuracion sin ajustar; la comparacion justa esta en `results/FAIR_COMPARISON.md` del repositorio.
- El brazo local queda aproximadamente 1,9 dB por detras, ya que cada cliente entrena con un solo escenario.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni capacidades multilingues.
- Licencia MIT: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamano de repo 0,0 GB en la metadata, aunque los checkpoints se distribuyen como archivos `.pt`.

## Enlaces

- Hugging Face: https://huggingface.co/Nathan226/federated-csi-feedback
- Repositorio GitHub: https://github.com/kabNath/federated-csi-feedback
- Comparacion justa: https://github.com/kabNath/federated-csi-feedback/blob/main/results/FAIR_COMPARISON.md
- Cita: Kabore, W. N. *Federated CSI Feedback.* 2026.
