# Falcon7211/loma-g

## Resumen

LoMa-G es un modelo de emparejamiento de puntos clave (keypoint matching) publicado en Hugging Face por el usuario Falcon7211, que empaqueta los pesos del matcher LoMa-G descrito en el articulo "LoMa: Local Feature Matching Revisited" (arXiv:2604.04931) en formato compatible con la libreria `transformers`. El modelo combina un detector de puntos clave SuperPoint nativo con una red de descriptores DeDoDe-G, y expone una interfaz de alto nivel mediante `AutoModelForKeypointMatching` para emparejar puntos entre pares de imagenes.

El problema que resuelve es el de la correspondencia de caracteristicas locales entre imagenes, una tarea fundamental en vision por computador (reconstruccion 3D, SLAM, emparejamiento de imagenes, registro). El checkpoint contiene 514.767.651 parametros en safetensors y ocupa 6,9 GB en el repositorio, con un tamano de descriptor de 1024 dimensiones y 16 cabezas de atencion.

La relevancia del modelo radica en su integracion nativa en `transformers`, que permite cargarlo con `AutoModelForKeypointMatching` y ejecutar inferencia con un `AutoImageProcessor`, ademas de incluir un script de conversion reproducible desde el checkpoint original de PyTorch. No obstante, la informacion publica disponible es muy limitada: no hay licencia declarada, no se especifican idiomas y no se han publicado resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcher LoMa (hidden size 1024, 16 cabezas) con red de descriptores DeDoDe-G (VGG-19 + dinov2-large auxiliar) y detector SuperPoint |
| Parametros totales | 514.767.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LoMa-G es un modelo de vision por computador para emparejamiento de caracteristicas locales, no un modelo de lenguaje. La arquitectura combina tres componentes: un detector de puntos clave SuperPoint (`magic-leap-community/superpoint`, revision `734450e9ffe229074f5998494ddc615475cdb20a`), una red de descriptores DeDoDe-G que emplea VGG-19 como backbone principal y `dinov2-large` como backbone auxiliar, y un matcher transformer con tamano oculto de 1024 y 16 cabezas de atencion. La entrada RGB por defecto es de 784x784 pixeles, y la conversion a escala de grises para SuperPoint se realiza con coeficientes BT.601 dentro del metodo `forward` de `LoMaForKeypointMatching`.

Los pesos publicados preservan la nomenclatura previa al renombrado (`transformers.*`) del matcher, con la matriz `Wqkv` ya dividida por cabeza y `to_qk` duplicado en `q_proj`/`k_proj`; el script `src/transformers/conversion_mapping.py` renombra esas claves al cargar. El autor proporciona un script de conversion (`convert_loma_to_hf.py`) para regenerar los pesos canonicos de `LoMaForKeypointMatching` a partir del checkpoint original de PyTorch (`loma_G.pth`, SHA-256 `9d925dc9861fb8e52489a1d2d2354780d5d38e34cbe0c6b10830d0ebe6055941`). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre el uso de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Deteccion de puntos clave en imagenes mediante SuperPoint integrado.
- Extraccion de descriptores locales con DeDoDe-G (VGG-19 + dinov2-large auxiliar).
- Emparejamiento de puntos clave entre pares de imagenes (`keypoint-matching`).
- Post-procesado de emparejamientos con umbral configurable (`threshold=0.2` en el ejemplo de la model card).
- Integracion nativa con `transformers` mediante `AutoImageProcessor` y `AutoModelForKeypointMatching`.
- Carga con `dtype="auto"` y `device_map="auto"` para reparto automatico entre dispositivos.
- Soporte de entrada RGB a 784x784 por defecto.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision para correspondencia de caracteristicas.

## Casos de uso

- Reconstruccion 3D multi-vista: el modelo empareja puntos clave entre pares de imagenes para alimentar pipelines de estructura desde movimiento (SfM) y fotogrametria, gracias a sus descriptores de 1024 dimensiones.
- SLAM visual: integrado en sistemas de odometria visual para estimar correspondencias entre fotogramas consecutivos y calcular movimiento de camara.
- Registro de imagenes medicas o satelitales: el emparejamiento de puntos clave permite alinear imagenes de la misma escena capturadas en momentos o sensores distintos.
- Emparejamiento de imagenes para realidad aumentada: el modelo localiza correspondencias entre la vista de camara y un marcador o mapa previo para anclar contenido virtual.
- Panoramicas y stitching: la deteccion y el emparejamiento de puntos clave permiten coser imagenes solapadas en mosaicos de alta resolucion.
- Verificacion de identidad de escenas: comparar si dos imagenes muestran la misma ubicacion u objeto mediante correspondencia geometrica de puntos clave.
- Benchmarking de investigacion en vision: servir como referencia reproducible (con script de conversion incluido) para comparar metodos de matching local en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,9 GB en safetensors; con 514,7 M de parametros en precision de 32 bits se requieren aproximadamente 2 GB solo para pesos, mas memoria para activaciones a 784x784 con backbone dinov2-large, por lo que se estiman en torno a 4-8 GB de VRAM en funcion del lote y la precision (no confirmado en la informacion disponible).
- GPU recomendadas: no disponible de forma explicita; por tamano, una GPU con al menos 8-16 GB (RTX 3080/4090, A100, H100) seria adecuada.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 y modelos con 12 GB o mas, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: `transformers` con `AutoModelForKeypointMatching` y `device_map="auto"`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoMa-G (Falcon7211/loma-g) | 514,7 M | Keypoint matching | no aplica | no disponible | Hugging Face, transformers |
| SuperPoint (magic-leap-community/superpoint) | no disponible | Deteccion de puntos clave | no aplica | no disponible | Hugging Face |
| DeDoDe-G | no disponible | Descripcion de caracteristicas | no aplica | no disponible | Repositorio original |
| LoMa original (davnords/LoMa) | no disponible | Keypoint matching | no aplica | no disponible | GitHub / PyTorch |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; es un riesgo relevante para produccion.
- No se especifican los idiomas soportados (dato no aplicable a un modelo de vision, pero ausente en la ficha).
- No hay benchmarks publicados que permitan validar la calidad del emparejamiento frente a alternativas.
- El modelo esta limitado a la tarea de keypoint matching; no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- La resolucion de entrada por defecto es 784x784; el rendimiento fuera de ese rango no esta documentado.
- Al ser un checkpoint convertido por un tercero (Falcon7211) a partir del release original, pueden existir diferencias sutiles respecto al modelo de referencia; el autor incluye un script de conversion y el SHA-256 del checkpoint fuente para mitigarlo.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si de emparejamientos erroneos en imagenes con texturas repetitivas o baja textura.
- No se documentan sesgos conocidos ni caveats adicionales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Falcon7211/loma-g
- Paper: https://arxiv.org/abs/2604.04931
- Repositorio LoMa: https://github.com/davnords/LoMa
- Checkpoint fuente: https://github.com/davnords/storage/releases/download/loma/loma_G.pth
- Detector SuperPoint: https://huggingface.co/magic-leap-community/superpoint
- Script de conversion: https://huggingface.co/Falcon7211/loma-g/blob/main/convert_loma_to_hf.py
