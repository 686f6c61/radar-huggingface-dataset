# Daemons-Q/qsh-medical-cxr14-fedavg-resnet18

## Resumen

El modelo `Daemons-Q/qsh-medical-cxr14-fedavg-resnet18` es un clasificador binario de imágenes de radiografía de tórax basado en ResNet-18, desarrollado por el usuario Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación "quantum-safe". El modelo está entrenado específicamente para detectar la presencia de derrame pleural (effusion) en radiografías frontales de tórax del dataset NIH ChestX-ray14, y se ha entrenado mediante federated averaging (FedAvg) sobre cuatro hospitales simulados.

La relevancia del modelo reside en su enfoque de privacidad: se distribuye en formato ONNX y safetensors, con un flujo de inferencia dividido que permite ejecutar la red hasta las 512 características agrupadas en el lado del propietario de los datos (el navegador del visitante) y la capa final bajo cifrado homomórfico CKKS. Con 11,18 millones de parámetros y una entrada de 224 px en un solo canal, está diseñado para demostraciones de aprendizaje federado con preservación de privacidad en el ámbito médico.

El modelo se compara explícitamente contra la línea base publicada por Wang et al. (CVPR 2017), que reporta un AUROC de 0,7585 para derrame pleural en el split oficial de ChestX-ray14. Este modelo alcanza un AUROC de 0,8065 en el mismo split, superando la línea base pero quedando por debajo de trabajos posteriores como el de Baltruschat et al. (2019), que reporta entre 0,818 y 0,822 con ResNet-38 a ResNet-101 a 448 px y metadatos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con stem de 1 canal, salida de 1 logit) |
| Parametros totales | 11.170.753 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | INT8 (evaluado con `auroc_int8` de 0,8063); no se detallan otros formatos |
| Idiomas soportados | No disponible (modelo de visión, no textual) |
| Licencia | NIH ChestX-ray14 terms (uso sin restricciones, atribución solicitada) |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo es una ResNet-18 estándar adaptada para clasificación binaria de radiografías de tórax. La arquitectura emplea un stem de un solo canal (las radiografías son imágenes en escala de grises) y produce un único logit como salida. La entrada es de 224×224 píxeles. El entrenamiento se realizó desde inicialización aleatoria (no se parte de pesos preentrenados en ImageNet) mediante federated averaging (FedAvg) sobre cuatro hospitales simulados, según se describe en la model card.

Los datos de entrenamiento provienen del dataset NIH ChestX-ray14: 112.120 radiografías frontales de tórax de 30.805 pacientes del NIH Clinical Center, en formato PNG de 1024 px, con 14 hallazgos extraídos de los informes radiológicos mediante procesamiento de lenguaje natural. Para este modelo se utiliza únicamente el hallazgo de derrame pleural (effusion). Las etiquetas son las minadas de los informes, no leídas por radiólogos; un re-etiquetado por radiólogos de 50 imágenes por hallazgo situó el valor predictivo positivo de derrame en el 70-74% (Oakden-Rayner, 2020). Se eliminaron 26 imágenes duplicadas (19 de train_val y 7 del conjunto de test), dejando el test en 25.589 de sus 25.596 imágenes originales. El entrenamiento utilizó entropía cruzada sin ponderar sobre hospitales donde entre el 8% y el 14% de las imágenes mostraban derrame.

Una innovación destacable es el flujo de inferencia dividido: la red hasta las 512 características agrupadas se ejecuta en claro en el lado del propietario de los datos (el navegador del visitante), mientras que la capa final se evalúa bajo cifrado CKKS sobre esas características. No se cifra ninguna otra parte del modelo. El modelo también incluye un mapa de calibración ajustado sobre 8.710 filas de validación (841 positivas) y evaluado sobre 25.589 filas de test (4.656 positivas), con parámetros `a = -0,915` y `b = 0,0525`.

## Capacidades

- Clasificación binaria de imágenes de radiografía de tórax para detectar derrame pleural (effusion) en un único logit.
- Inferencia en formato ONNX, compatible con onnxruntime-web para ejecución en navegador.
- Inferencia dividida con preservación de privacidad: características en claro en el lado del propietario y capa final bajo cifrado homomórfico CKKS.
- Cuantización INT8 con pérdida mínima de rendimiento (AUROC de 0,8063 frente a 0,8065 en precisión completa; 134 decisiones diferentes en el punto de operación).
- Mapa de calibración incluido para convertir logits en probabilidades de riesgo calibradas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión especializado).
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades.

## Casos de uso

- Detección asistida de derrame pleural en radiografías de tórax: el modelo clasifica imágenes frontales de 224 px y devuelve un logit con un punto de operación calibrado (sensibilidad del 88,3% y especificidad del 54,9% en el punto de operación de logit -2,285), adecuado como herramienta de triaje o segunda lectura en entornos con volumen alto de radiografías.
- Aprendizaje federado con preservación de privacidad: el modelo está entrenado con FedAvg sobre cuatro hospitales simulados y su flujo de inferencia dividida permite que el propietario de los datos ejecute la red hasta las 512 características en su navegador sin exponer los datos originales, mientras la capa final se evalúa bajo cifrado CKKS.
- Demostración de orquestación quantum-safe: forma parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, por lo que se usa como componente de una demo de orquestación con criptografía post-cuántica y cifrado homomórfico, no como sistema clínico de producción.
- Evaluación de modelos médicos en navegador: al distribuirse en ONNX y ser compatible con onnxruntime-web, puede integrarse en aplicaciones web que ejecuten la inferencia localmente en el cliente sin enviar imágenes a un servidor.
- Investigación sobre calibración en clasificación médica: el modelo incluye un mapa de calibración con métricas detalladas (Brier score de 0,1205 a 0,1202; log-loss de 0,3816 a 0,3799; CORP MCB de 0,00100 a 0,00071) que sirve como caso de estudio para métodos de calibración en modelos entrenados de forma federada.
- Benchmarking de cuantización INT8 en modelos médicos: los datos publicados permiten comparar el impacto de la cuantización INT8 en AUROC (0,8063 frente a 0,8065) y en decisiones al punto de operación (134 diferencias sobre 25.589 imágenes), útil para investigar despliegue eficiente en dispositivos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC (test oficial) | 0,806452 |
| AUROC-AP (solo proyecciones AP) | 0,774082 |
| AUROC con cuantizacion INT8 | 0,806264 |
| AUROC en proyecciones PA | 0,842801 |
| AUROC con caracteristicas INT8 y cabeza | 0,806259 |
| Sensibilidad en punto de operacion | 0,882947 |
| Especificidad en punto de operacion | 0,549276 |
| Logit en punto de operacion | -2,284995 |
| Imagenes de test | 25.589 |
| Pacientes de test | 2.797 |
| Positivos de test | 4.656 |
| Diferencia maxima absoluta ONNX vs Torch (logit) | 1,22e-05 |
| Decisiones INT8 diferentes en punto de operacion | 134 |
| Tiempo de entrenamiento (wall clock) | 7.513,3 s |
| Brier score (raw a calibrado) | 0,120466 a 0,120174 |
| Log-loss (raw a calibrado) | 0,381644 a 0,379885 |
| CORP miscalibration MCB (raw a calibrado) | 0,001004 a 0,000712 |
| Brier skill frente a tasa base | 0,1926 |

Comparación con líneas base publicadas:

| Modelo | AUROC (Effusion) | Notas |
|---|---|---|
| Este modelo (ResNet-18, 224 px, FedAvg) | 0,8065 | Entrenado desde cero, un hallazgo |
| Wang et al. (CVPR 2017), ResNet-50 | 0,7585 | ImageNet preentrenado, solo capas finales, 14 hallazgos |
| Baltruschat et al. (2019), ResNet-38 a -101, 448 px | 0,818 a 0,822 | Con edad, sexo y vista como entradas |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 11,18 millones de parámetros; en FP32 ocupa aproximadamente 45 MB de pesos, y en INT8 alrededor de 11 MB. La VRAM total depende del tamaño de lote y de las activaciones intermedias, pero es inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100, H100 o T4 para despliegues en servidor.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en CPU y en navegador mediante onnxruntime-web.
- Opciones de despliegue: ONNX Runtime (incluido onnxruntime-web para navegador), llama.cpp no aplica (no es un modelo de lenguaje), vLLM no aplica, TGI no aplica. El despliegue natural es ONNX Runtime en servidor o cliente, o mediante el flujo dividido con cifrado CKKS descrito en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tiempo de entrenamiento registrado es de 7.513,3 segundos, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUROC (Effusion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ResNet-18, FedAvg) | 11,18 M | Imagen 224 px, 1 canal | 0,8065 | NIH ChestX-ray14 terms | Hugging Face (ONNX, safetensors) |
| Wang et al. (CVPR 2017), ResNet-50 | No disponible en la ficha | Imagen (resolución no especificada) | 0,7585 | Publicación académica | Paper y dataset NIH |
| Baltruschat et al. (2019), ResNet-38 a -101 | No disponible en la ficha | Imagen 448 px + edad, sexo, vista | 0,818 a 0,822 | Publicación académica | Paper (Sci Rep 2019) |

La comparación es orientativa: los protocolos de entrenamiento difieren (este modelo usa FedAvg sobre cuatro hospitales simulados, entrada de 224 px, un solo hallazgo y entrenamiento desde cero; las líneas base usan preentrenamiento en ImageNet, resolución de 448 px y metadatos adicionales en el caso de Baltruschat et al.).

## Limitaciones y advertencias

- Las etiquetas del dataset NIH ChestX-ray14 se minaron de informes radiológicos mediante NLP, no fueron leídas por radiólogos; el valor predictivo positivo de derrame se estimó en 70-74% en un re-etiquetado de 50 imágenes por hallazgo (Oakden-Rayner, 2020).
- El modelo está entrenado con entropía cruzada sin ponderar sobre hospitales con prevalencia de derrame del 8-14%, mientras que el split de test tiene una prevalencia del 18,2%; la sigmoide sin calibrar tiene una media del 18,4% en test, por lo que las probabilidades sin calibrar no deben interpretarse como riesgo clínico.
- El punto de operación tiene una especificidad baja (54,9%) frente a una sensibilidad alta (88,3%), lo que implica una tasa considerable de falsos positivos si se usa tal cual.
- El modelo solo detecta derrame pleural (un hallazgo de los 14 del dataset) y solo en radiografías frontales; no es una herramienta de diagnóstico general.
- Las proyecciones AP tienen peor rendimiento (AUROC 0,774) que las PA (AUROC 0,842), y el split de test contiene una mayor proporción de AP que el de entrenamiento.
- El modelo se entrenó desde inicialización aleatoria, sin preentrenamiento en ImageNet, lo que limita su rendimiento frente a modelos con preentrenamiento y mayor resolución.
- La licencia NIH ChestX-ray14 terms no impone restricciones de uso, pero solicita atribución al NIH Clinical Center y la cita del paper de Wang et al. (CVPR 2017); las etiquetas opcionales MAPLEZ del mismo directorio son CC BY-NC 4.0 y no se usan.
- El modelo forma parte de una demostración de orquestación quantum-safe; no se ha validado para uso clínico en producción y no debe emplearse como dispositivo médico sin las certificaciones correspondientes.
- No se dispone de información sobre sesgos demográficos, robustez frente a dominios distintos al NIH Clinical Center ni comportamiento con imágenes de otras instituciones.
- El flujo de inferencia dividida con cifrado CKKS solo cifra la capa final sobre las 512 características agrupadas; el resto de la red se evalúa en claro en el lado del propietario de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-medical-cxr14-fedavg-resnet18
- Repositorio del proyecto QSMPC-QKD-QHE-AI-Hybrid: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Dataset NIH ChestX-ray14 y licencia: https://nihcc.app.box.com/v/ChestXray-NIHCC
- Paper de referencia (Wang et al., CVPR 2017): https://arxiv.org/abs/1705.02315
