# miguelag99/BEVPredFormer

## Resumen

BEVPredFormer es un modelo de visión por computador para conducción autónoma desarrollado por Miguel Antunes-García y colaboradores (Universidad de Alcalá, según la afiliación del paper TGRIP). Predice instancias futuras de vehículos en representación Bird's-Eye View (BEV) a partir de un barrido multicámara de nuScenes (3 fotogramas pasados, 6 cámaras), resolviendo el problema de la predicción de movimiento e instancias en entornos de tráfico.

Se trata del baseline del paper TGRIP: la misma red sin la rama semántica guiada por texto que sí incorpora la versión completa. El checkpoint corresponde a la configuración de largo alcance, con una rejilla BEV de 100 m × 100 m a 0,5 m/celda (200 × 200). El modelo tiene 111.566.052 parámetros y se distribuye en formato safetensors bajo licencia MIT.

Es relevante porque sirve como referencia reproducible para evaluar el impacto de la supervisión semántica con modelos visión-lenguaje en tareas de predicción de instancias, y porque su licencia permisiva y su tamaño moderado lo hacen accesible para investigación en predicción de movimiento en BEV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de predicción de instancias en BEV (baseline de TGRIP, sin rama semántica) |
| Parametros totales | 111.566.052 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería tgrip, PyTorch Model Hub Mixin) |

## Arquitectura y entrenamiento

BEVPredFormer es el baseline de TGRIP: la misma red de predicción de instancias en BEV sin la rama semántica que, durante el entrenamiento de la versión completa, supervisa las características BEV con semántica de instancias generada por un modelo visión-lenguaje. En esta versión esa rama no existe, ni en entrenamiento ni en inferencia.

El modelo procesa un barrido multicámara de nuScenes (3 fotogramas pasados, 6 cámaras) y produce mapas BEV de segmentación (`binimg`), centerness, offsets y flujo (`flow`), cada uno con forma (B, T, C, H, W). La rejilla BEV cubre 100 m × 100 m a 0,5 m/celda (200 × 200). El postprocesado de instancias usa NMS con kernel 9 y umbral de confianza 0,1, valores almacenados en `config.json` bajo `postproc_kwargs`. La red depende de operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que requiere el entorno TGRIP (Docker + uv) para ejecutarse. No se dispone de detalles sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset más allá de nuScenes.

## Capacidades

- Predicción de instancias futuras de vehículos en representación BEV a partir de entrada multicámara.
- Detección de objetos en BEV (pipeline `object-detection`).
- Predicción de movimiento mediante mapas de flujo (`flow`).
- Segmentación binaria en BEV (`binimg`), centerness y offsets para postprocesado de instancias.
- Procesamiento de secuencias temporales de 3 fotogramas y 6 cámaras (nuScenes).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Predicción de trayectorias de vehículos en planificación de conducción autónoma: el modelo genera mapas de flujo e instancias futuras en BEV que un planificador puede consumir para anticipar movimientos de vehículos cercanos en un radio de 100 m.
- Evaluación comparativa de baselines en investigación: al ser el baseline oficial de TGRIP, permite medir de forma reproducible la ganancia de la rama semántica guiada por texto frente a la red sin ella.
- Detección y seguimiento de objetos en BEV para percepción multicámara: la salida de segmentación, centerness y offsets se postprocesa con NMS (kernel 9, umbral 0,1) para obtener instancias de vehículos.
- Desarrollo de sistemas de alerta de colisión: la predicción de instancias futuras a largo alcance (rejilla de 100 m) permite identificar vehículos que entrarán en la trayectoria del ego-vehículo.
- Generación de datos sintéticos de ocupación BEV para entrenamiento de otros módulos: los mapas de flujo y segmentación pueden usarse como pseudoetiquetas en pipelines de percepción.
- Benchmarking de operadores CUDA personalizados: el modelo sirve para validar implementaciones de MultiScaleDeformableAttention y spconv en entornos Docker con uv.
- Investigación en predicción de instancias en nuScenes: punto de partida para experimentos de ablación sobre supervisión semántica y representaciones BEV.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre nuScenes val:

| Configuracion | IoU | VPQ |
|---|---:|---:|
| Long range | 43.50 | 35.65 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 111,5 M de parámetros en fp32 los pesos ocupan aproximadamente 0,45 GB, a lo que hay que sumar activaciones de la rejilla BEV 200 × 200 y los mapas multicámara.
- GPU recomendadas: no disponible; el modelo requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que necesita GPU NVIDIA compatible con CUDA.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con suficiente VRAM para las activaciones (no se especifica el mínimo), pero no hay datos confirmados.
- Opciones de despliegue: entorno TGRIP (Docker + uv) con la librería `tgrip`; carga mediante `TGRIPModel.from_pretrained("miguelag99/BEVPredFormer")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de comparación documentado es la versión completa de TGRIP (con rama semántica), cuyos resultados no se incluyen en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento (nuScenes val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEVPredFormer (baseline TGRIP) | 111.566.052 | no aplica | IoU 43.50, VPQ 35.65 | MIT | Hugging Face |
| TGRIP completo | no disponible | no aplica | no disponible | no disponible | repo del paper |
| Otros modelos BEV | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena exclusivamente con nuScenes, por lo que su generalización a otras ciudades, sensores o condiciones de iluminación no está documentada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones de instancias falsas positivas, mitigado parcialmente por el umbral de confianza 0,1 y el NMS con kernel 9.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene capacidades multilingües. El alcance espacial está limitado a la rejilla BEV de 100 m × 100 m.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligación de mantener el aviso de copyright.
- Caveats para producción: requiere operadores CUDA personalizados y el entorno TGRIP (Docker + uv); no es un checkpoint autónomo en PyTorch estándar. La rama semántica del paper no está incluida en este checkpoint. El número de descargas (36) y likes (0) indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- [Hugging Face: miguelag99/BEVPredFormer](https://huggingface.co/miguelag99/BEVPredFormer)
- [Paper TGRIP (arXiv:2607.04812)](https://arxiv.org/abs/2607.04812)
- [Repositorio GitHub TGRIP](https://github.com/miguelag99/TGRIP)
- [Artículo en Image and Vision Computing (ScienceDirect)](https://www.sciencedirect.com/science/article/pii/S0262885626004075)
- [Diagrama de arquitectura](https://raw.githubusercontent.com/miguelag99/TGRIP/main/docs/architecture.png)
