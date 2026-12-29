# faywho/attn-dist-net-v5-pannuke

## Resumen

Attn-Dist-Net v5 (PanNuke) es un modelo de segmentación de instancias de núcleos celulares con clasificación en cinco clases (Neoplastic, Inflammatory, Connective, Dead y Epithelial) sobre parches de histopatología teñidos con H&E. Lo desarrolla el autor de Hugging Face `faywho` y se distribuye con licencia MIT, aunque la propia model card lo restringe a uso de investigación y lo declara no apto para diagnóstico clínico.

Arquitectura de tipo HoVer-Net: un encoder `tu-convnextv2_tiny.fcmae_ft_in22k_in1k` con cabezas de predicción de mapas horizontales/verticales (`hv_map`), máscara binaria de núcleos (`mask_logits`) y logits de tipo celular (`type_logits`), con supervisión de tipos mediante focal loss ponderada por clase. El checkpoint contiene 33.415.167 parámetros y el repositorio ocupa 0,3 GB; no se especifica longitud de contexto porque el modelo es puramente visual.

Es relevante porque publica resultados en el split Fold 1 → calibración Fold 2 → evaluación única en Fold 3, con métricas competitivas frente a HoVer-Net y HoVer-NeXt Tiny en PanNuke (bPQ 0,6628; mPQ 0,4578; Dice 0,8417), y porque ofrece exportación ONNX verificada frente a PyTorch CPU con diferencia máxima absoluta de 5,13e-10, lo que simplifica el despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN jerárquica tipo HoVer-Net con encoder ConvNeXtV2 Tiny (33,4 M de parámetros) y cabezas de máscara, mapas HV y clasificación de tipo |
| Parametros totales | 33.415.167 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión sobre parches de imagen) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors en precisión de entrenamiento y grafo ONNX) |
| Idiomas soportados | No disponible (modelo de imagen, sin texto) |
| Licencia | MIT (con aviso de uso exclusivo en investigación) |
| Formato de pesos | safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

El modelo sigue el esquema HoVer-Net: un backbone ConvNeXtV2 Tiny preentrenado en ImageNet-22k (etiqueta `fcmae_ft_in22k_in1k`) extrae características y tres cabezas predicen la máscara binaria de núcleos, los mapas horizontales/verticales usados para separar instancias solapadas y los logits de clasificación en cinco tipos celulares. La supervisión de tipos usa focal loss ponderada por clase, lo que explica el comportamiento desigual entre clases (Neoplastic 0,5719 de PQ frente a Dead 0,0887).

El entrenamiento se hizo sobre PanNuke Fold 1, la calibración de posprocesado sobre Fold 2 (`mask_threshold=0.6`, `peak_threshold=0.45`, `min_size=30`, `gaussian_sigma=1.0`, `peak_window_size=7`) y la evaluación se realizó una sola vez sobre Fold 3 no visto, con test-time augmentation de 8 vistas D4, sobre 2.722 parches. La model card no detalla el número de épocas, el tamaño de batch ni los datos de aumento, por lo que esos datos quedan como no disponibles.

## Capacidades

- Segmentación de instancias de núcleos en parches de histopatología H&E, con separación de núcleos solapados mediante mapas HV.
- Clasificación simultánea de cada instancia en cinco clases: Neoplastic, Inflammatory, Connective, Dead y Epithelial.
- Recuento de núcleos por parche (el modelo reporta Count MAE de 4,29 en Fold 3).
- Exportación a ONNX con salidas `mask_logits`, `hv_map` y `type_logits`, verificada frente a PyTorch CPU.
- Parámetros de posprocesado calibrados incluidos en `config.json`, lo que permite reproducir el pipeline sin ajustes manuales.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingües: es un modelo de visión de dominio específico.

## Casos de uso

- Análisis exploratorio de biopsias en investigación: aplicar el modelo a parches de H&E para obtener mapas de instancias y recuentos por tipo celular, útil para cuantificar densidad de infiltrado inflamatorio o proporción de células neoplásicas en estudios de cohorte.
- Preprocesado para pipelines de patología computacional: usar `mask_logits` y `hv_map` como entrada de modelos posteriores (clasificación de tejido, gradación tumoral) gracias a la exportación ONNX y a las salidas separadas del grafo.
- Validación de algoritmos de segmentación: emplear el checkpoint como línea base reproducible en PanNuke Fold 3 con las métricas publicadas (bPQ, mPQ, Dice, PQ, AJI+, RQ, SQ) para comparar métodos propios bajo el mismo protocolo.
- Control de calidad de anotaciones: detectar discrepancias entre las máscaras predichas y las anotaciones manuales en conjuntos de entrenamiento, señalando parches con recuentos anómalos (Count MAE 4,29 como referencia).
- Despliegue en servidor ligero: el peso de 33,4 M de parámetros (0,3 GB de repo) permite servir inferencia en CPU o GPU modesta; el autor publica un servidor FastAPI y un visor en navegador en su repositorio de GitHub.
- Selección de regiones de interés: usar la máscara binaria de núcleos para filtrar parches con poca celularidad antes de pasarlos a modelos más costosos, reduciendo el cómputo total del pipeline.
- Estudio comparativo de fenotipos celulares: analizar la distribución de las cinco clases por parche, teniendo en cuenta la baja fiabilidad de la clase Dead (PQ 0,0887) y evitando conclusiones clínicas.

## Benchmarks y rendimiento

Evaluación en PanNuke Fold 3 (n = 2.722 parches), 8-vistas D4 TTA:

| Metrica | v5 (esta release) | v4 |
|---|---|---|
| bPQ (tejido agrupado) | 0,6628 | 0,6553 |
| mPQ (5 clases) | 0,4578 | 0,4404 |
| Dice por parche | 0,8417 [0,8374; 0,8461] | 0,8417 |
| IoU por parche | 0,7401 [0,7354; 0,7452] | 0,7400 |
| AJI+ por parche | 0,6850 [0,6797; 0,6905] | 0,6816 |
| PQ por parche | 0,6434 [0,6378; 0,6494] | 0,6370 |
| RQ (F1 de detección) | 0,7732 | 0,7681 |
| SQ (calidad de segmentación) | 0,8174 | 0,8140 |
| Count MAE | 4,29 | 4,64 |

PQ por clase en Fold 3:

| Clase | PQ |
|---|---|
| Neoplastic | 0,5719 |
| Inflammatory | 0,5030 |
| Epithelial | 0,4989 |
| Connective | 0,4701 |
| Dead | 0,0887 |

Referencias citadas por el autor (medias de validación cruzada de 3 folds en PanNuke, protocolo no estrictamente idéntico): HoVer-Net bPQ 0,659 / mPQ 0,463; HoVer-NeXt Tiny bPQ 0,651 / mPQ 0,473–0,477.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 33,4 M de parámetros, los pesos en FP32 ocupan aproximadamente 134 MB, por lo que la inferencia cabe en cualquier GPU consumer con varios GB de VRAM libres; el consumo real depende del tamaño del parche y del batch.
- GPU recomendadas: no disponibles en la documentación. Cualquier GPU NVIDIA con soporte CUDA (por ejemplo RTX 3060, RTX 4090, A100, H100) puede ejecutar el modelo; para cargas masivas conviene una GPU de datacenter.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se publican cifras de VRAM pico ni de latencia por parche.
- Opciones de despliegue: PyTorch (`model.safetensors`), ONNX Runtime (`model.onnx`), y el servidor FastAPI y visor web del repositorio del autor. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | bPQ (PanNuke) | mPQ (PanNuke) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Attn-Dist-Net v5 (PanNuke) | 33,4 M | Parches H&E, sin contexto textual | 0,6628 (Fold 3) | 0,4578 (Fold 3) | MIT | Hugging Face (`faywho/attn-dist-net-v5-pannuke`) |
| HoVer-Net (referencia publicada) | No disponible | Parches H&E | 0,659 (CV 3 folds) | 0,463 (CV 3 folds) | No disponible en la info | Publicación científica |
| HoVer-NeXt Tiny (referencia publicada) | No disponible | Parches H&E | 0,651 (CV 3 folds) | 0,473–0,477 (CV 3 folds) | No disponible en la info | Publicación científica |
| Attn-Dist-Net v4 | No disponible | Parches H&E | 0,6553 (Fold 3) | 0,4404 (Fold 3) | MIT | Versión anterior del mismo autor |

Advertencia: los números de validación cruzada de 3 folds y los de un único split Fold 1→2→3 no son protocolos estrictamente equivalentes, según indica el propio autor.

## Limitaciones y advertencias

- Uso exclusivamente en investigación: la model card declara explícitamente que el modelo no está aprobado ni destinado a diagnóstico clínico ni a gestión de pacientes, aunque la licencia sea MIT.
- Clase Dead muy poco fiable: PQ de 0,0887 frente a 0,5719 de Neoplastic; no debe usarse para cuantificar células muertas sin validación adicional.
- Evaluación en un único split: las métricas provienen de Fold 3 con calibración en Fold 2; no hay validación cruzada completa ni intervalos de confianza más allá de los reportados para Dice, IoU, AJI+ y PQ.
- Riesgo de alucinación en el sentido de falsos positivos/negativos de segmentación: el Count MAE de 4,29 implica errores de recuento por parche que se acumulan en análisis de densidad.
- Dependencia de los parámetros de posprocesado calibrados (`mask_threshold=0.6`, `peak_threshold=0.45`, `min_size=30`, `gaussian_sigma=1.0`, `peak_window_size=7`); cambiarlos o no aplicarlos altera las métricas publicadas.
- Dominio restringido a parches H&E de PanNuke; no hay evidencia de generalización a otras tinciones, escáneres o resoluciones.
- Sin datos sobre sesgos demográficos, de centro clínico o de tipo de tejido en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.
- No se especifican requisitos de hardware, latencia ni consumo de VRAM, lo que obliga a medirlos antes de dimensionar un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faywho/attn-dist-net-v5-pannuke
- Repositorio de código (entrenamiento, servidor FastAPI y visor): https://github.com/VampFay/attn-dist-net
- Ficha del encoder base en Hugging Face (etiqueta de la model card): `tu-convnextv2_tiny.fcmae_ft_in22k_in1k`
- Dataset citado: PanNuke (no se proporciona URL en la información disponible)
- No se han proporcionado enlaces a papers, blogs ni demos adicionales.
