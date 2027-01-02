# DeepLense/Astreon-Roman-22M

## Resumen

Astreon-Roman-22M es un codificador de imágenes auto-supervisado desarrollado por DeepLense para recortes astronómicos multibanda. Se entrenó desde cero sobre 1.495.159 cutouts del Wide Field Instrument (WFI) del Nancy Grace Roman Space Telescope de la NASA, y produce un mapa de características espacial para segmentación y un vector de 192 dimensiones tras el pooling para clasificación o regresión.

El modelo emplea una arquitectura híbrida ConvNeXt más transformer: un encoder de 15,8 M de parámetros procesa cada banda con una red compartida condicionada por longitud de onda e identidad de filtro, y una atención entre bandas combina las disponibles en cada posición. Los 22,6 M de parámetros totales incluyen las cabezas de proyección y predicción de catálogo utilizadas durante el preentrenamiento; la inferencia downstream solo requiere el encoder.

Su relevancia radica en ser un backbone sensor-agnóstico pensado para datos del Roman Space Telescope antes de su despliegue operativo, lo que permite desarrollar pipelines de extracción de características, segmentación y clasificación de galaxias sobre datos simulados o tempranos. La licencia MIT y el formato safetensors facilitan su integración en investigación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida ConvNeXt + transformer de 8 capas con atencion entre bandas; encoder con red compartida condicionada por longitud de onda y filtro |
| Parametros totales | 22.575.825 (22,6 M), incluidos cabezas de proyeccion y prediccion de catalogo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 8 bandas x 128 x 128 pixeles |
| Tipos de cuantizacion | No disponible (pesos safetensors en float32) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El encoder procesa un tensor float32 de forma (B, 8, 128, 128) en el orden de filtros F062, F087, F106, F129, F146, F158, F184 y F213, con una escala de pixel de entrenamiento de 0,055 arcsec por píxel. Cada banda pasa por una red compartida condicionada por longitud de onda e identidad de filtro, y una atención entre bandas combina las bandas disponibles en cada posición. Bloques ConvNeXt y un transformer de ocho capas codifican la estructura espacial. El encoder devuelve un mapa de características de forma (B, 192, 32, 32) tras pooling y tokens por banda `band_tokens` de forma (B, 8, 96, 32, 32).

El preentrenamiento es auto-supervisado con enfoque JEPA/LeJEPA sobre 1.495.159 cutouts del WFI del Roman Space Telescope, con cabezas auxiliares de proyección y predicción de catálogo. El modelo implementa el nombre de clase `AstroFM` por compatibilidad con el checkpoint y mantiene un diseño sensor-agnóstico que permite cambiar entre datos de Rubin y Roman. No se especifica en la información disponible el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO, algo esperable en un modelo de visión sin componente generativo de texto.

## Capacidades

- Extracción de características de imágenes astronómicas multibanda (8 filtros) mediante un encoder auto-supervisado.
- Segmentación semántica e instancias a partir del mapa espacial de características (B, 192, 32, 32).
- Clasificación y regresión mediante pooling con ventana gaussiana y cabezas downstream (logistic regression, MLP, decodificadores convolucionales).
- Manejo nativo de filtros ausentes: se pone a cero el plano completo de la banda no disponible y el modelo mantiene el rendimiento en ciertas condiciones (ver benchmarks).
- Tokens por banda (`band_tokens`) para análisis por longitud de onda.
- Sensibilidad al dominio: entrenado para WFI del Roman Space Telescope y con transferencia evaluada a DESI Legacy Imaging Surveys y Pan-STARRS1.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de morfología galáctica: con el encoder congelado y una regresión logística sobre el vector de 192 dimensiones se alcanza un 76,0 % de accuracy en Galaxy10, lo que permite montar pipelines de etiquetado morfológico sobre catálogos del Roman WFI.
- Segmentación de estructuras galácticas: los mapas espaciales alimentan decodificadores convolucionales para delinear brazos espirales (IoU de 0,694) y barras (IoU de 0,509) en estudios tipo Galaxy Zoo 3D.
- Regresión de propiedades físicas de galaxias: cabezas MLP sobre las características estiman cinco propiedades de PROVABGS con R² medio de 0,513, útiles para estimación rápida de parámetros estelares.
- Búsqueda y recuperación por similitud: los embeddings de 192 dimensiones permiten construir índices vectoriales para recuperar objetos similares en catálogos romanos, por ejemplo candidatas a galaxias con morfología inusual.
- Preprocesado de pipelines de ciencia del Roman Space Telescope: integrar el encoder como extractor de características congelado en fases tempranas del desarrollo de análisis, evitando reentrenar desde cero.
- Evaluación de transferencia entre surveys: al ser sensor-agnóstico, permite comparar codificaciones entre datos de Roman WFI, DESI Legacy Imaging Surveys y Pan-STARRS1 (con reentrenamiento de estandarizadores y cabezas).
- Detección de objetos con filtros parcialmente disponibles: el mecanismo de máscara por banda permite mantener extracción de características incluso con un solo filtro disponible (por ejemplo, solo `r`).

## Benchmarks y rendimiento

Evaluación con el encoder congelado y cabezas específicas ajustadas sobre imágenes `griz` de 96 x 96 píxeles de DESI Legacy Imaging Surveys, excluyendo objetos a menos de 40 arcsec de fuentes en los datasets de preentrenamiento.

| Tarea | Readout | Resultado (test) |
|---|---|---|
| Galaxy10 morfología | Regresión logística | 76,0 % accuracy; F1 macro 72,9 % |
| Galaxy10 morfología | MLP de una capa oculta | 69,8 % accuracy |
| PROVABGS propiedades galácticas | MLP | R² medio 0,513 |
| Galaxy Zoo 3D brazos espirales | Decodificador convolucional | IoU medio 0,694 |
| Galaxy Zoo 3D barras | Decodificador convolucional | IoU medio 0,509 |

Sobre filtros ausentes: con solo la banda `r` disponible en test, el accuracy en Galaxy10 fue del 46,0 % para una probe lineal entrenada solo con `griz` y del 74,6 % para una única probe entrenada con las combinaciones `griz`, `grz`, `gr` y `r`. Esto indica que conviene entrenar la cabeza downstream con las combinaciones de filtros esperadas en inferencia. No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder tiene 15,8 M de parámetros; en float32 son unos 63 MB de pesos, más activaciones de un tensor de entrada (B, 8, 128, 128) y un mapa de (B, 192, 32, 32). Para B=1 el pico es de unos cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4090 y también en A100/H100 para lotes grandes en procesamiento masivo.
- Cabe en GPU de consumo sin problemas, incluso en tarjetas de gama media.
- Opciones de despliegue: PyTorch directo con `safetensors.torch.load_file` y el módulo `pretrain_astrofm.py`; exportación a ONNX u otras ruedas no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astreon-Roman-22M | 22,6 M | 8 x 128 x 128 píxeles, 8 filtros | 76,0 % Galaxy10; IoU 0,694 brazos | MIT | Hugging Face |
| Otros modelos astronómicos tipo AstroFM (misma familia) | No disponible | No disponible | No disponible | No disponible | Colección DeepLense/Astreon |
| Backbones generalistas de visión (ViT, ConvNeXt) | No disponible | No disponible | No disponible | No disponible | No disponible |

En la información proporcionada solo se identifica como alternativa de la misma familia el conjunto de modelos Astreon (colección DeepLense/Astreon) y el uso del módulo `pretrain_astrofm`.

## Limitaciones y advertencias

- Entrenado específicamente sobre cutouts del Roman WFI; el rendimiento fuera de ese dominio depende de fases de reentrenamiento de estandarizadores y cabezas (documentado para PS1 y DESI).
- Modo de fallo documentado con filtros ausentes: una probe entrenada solo con `griz` cae al 46,0 % en Galaxy10 cuando solo está disponible la banda `r`; hay que entrenar con las combinaciones esperadas.
- Requiere preprocesado preciso (recorte central 160 → 128, estimación de cielo enmascarando fuentes con dilatación de 3 píxeles, filtro con menos de 500 píxeles libres descartado, normalización `asinh((flux - sky) / noise)`); desviaciones introducen sesgos sistemáticos.
- Los filtros `F062` a `F213` tienen un orden y una máscara de disponibilidad fijos; cambiar el orden o eliminar planos sin la máscara correcta produce resultados incorrectos.
- El modelo no produce texto ni razonamiento simbólico; no es un LLM ni un VLM.
- La licencia MIT permite uso comercial, pero no se documentan garantías ni evaluación de sesgos astronómicos.
- El repo ocupa 0,2 GB; verificar el requisito de Python 3.12 y dependencias de `requirements.txt` antes de integrar.
- Riesgo de alucinación no aplica como tal (no genera texto), pero sí hay riesgo de predicciones confiadas fuera de la distribución de preentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/DeepLense/Astreon-Roman-22M
- Proyecto: https://deeplense.org/astreon
- Paper principal (arXiv:2612.45362): https://arxiv.org/abs/2612.45362
- Paper secundario citado (arXiv:2412.02527): https://arxiv.org/abs/2412.02527
- Colección DeepLense/Astreon: https://huggingface.co/collections/DeepLense/astreon
- Dataset: https://huggingface.co/datasets/MaxRonce/MMU_Roman_WFI
