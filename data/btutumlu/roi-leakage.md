# Btutumlu/roi-leakage

## Resumen

`roi-leakage` es un repositorio de artefactos de investigación publicado por Btutumlu (B. Tutumlu, A. Uğur y V. Tataroğlu, Universidad de Pamukkale, 2026) que acompaña al artículo "Sağlık Verilerinde Homomorfik Şifreleme ve Zafiyet Analizi" (análisis de vulnerabilidades y cifrado homomórfico en datos de salud). No es un modelo de lenguaje generativo, sino un conjunto de pesos de redes neuronales convolucionales (ResNet-18, U-Net y modelos compactos "Model D/D2/C") preparados para inferencia bajo cifrado homomórfico CKKS con la librería TenSEAL, junto con las predicciones almacenadas de los experimentos del artículo.

El hallazgo central que documenta el repositorio es que el cifrado homomórfico selectivo por región de interés (ROI) filtra el diagnóstico a través del contexto visible: un atacante que solo ve la parte no cifrada de la imagen (el contexto alrededor del ROI) puede predecir la etiqueta con AUC macro de 0,9759 en resonancia magnética cerebral y 0,9932 en COVID-QU-Ex. La propuesta FoveaHE (cifrado completo foveado) evita esa fuga manteniendo AUC de 0,948 y 0,954 respectivamente sobre representaciones cifradas.

El repositorio ocupa 3,0 GB, incluye manifiesto SHA-256 de todos los ficheros y está etiquetado con `pytorch`, `homomorphic-encryption`, `ckks`, `tenseal`, `medical-imaging`, `privacy`, `brain-mri` y `chest-x-ray`. Es relevante ahora porque cuantifica un riesgo de privacidad poco discutido en el despliegue de inferencia médica con cifrado parcial y ofrece pesos reproducibles para auditar esquemas alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales: ResNet-18 (atacante de contexto y extractor congelado), U-Net (segmentación pulmonar) y modelos compactos "Model D, D2, C" para inferencia cifrada CKKS |
| Parametros totales | No disponible de forma agregada; el repositorio contiene múltiples modelos. ResNet-18 estándar ~11,7 M; el resto no se detalla |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos están preparados para CKKS (punto fijo/escala), con normalización y estandarización plegadas en los pesos |
| Idiomas soportados | Turco (etiqueta `tr`); la documentación del repositorio está en turco e inglés |
| Licencia | No disponible (el repositorio no declara licencia; los datasets de origen son CC BY 4.0 y CC BY-SA 4.0) |
| Formato de pesos | `.npz` (modelos cifrables), `.pt` (U-Net), directorios de checkpoints PyTorch, `hf_manifest.json` con tamaños y SHA-256 |

## Arquitectura y entrenamiento

El repositorio agrupa varios componentes. Los modelos "Model D, D2 y C" son redes compactas diseñadas para ejecutarse sobre tensores cifrados CKKS; sus pesos incorporan la estandarización y la normalización por lotes plegadas, de modo que la inferencia cifrada no requiere operaciones no homomórficas. Se publican cinco semillas por configuración (`fovea_<dato>_<modelo>_<representación>_s<semilla>_<split>.npz`), además de una variante de "resumen cifrado" que combina un extractor ResNet-18 congelado con los modelos D/D2 cifrados.

El atacante de contexto es una ResNet-18 preentrenada en ImageNet, entrenada sobre dos vistas: la imagen completa sin cifrar y la vista Π_ROI (lo que el servidor observa cuando solo se cifra el ROI). En resonancia magnética cerebral se entrenaron cinco modelos (validación cruzada de 5 pliegues). Los pesos del atacante se reentrenaron el 1 de octubre de 2026 con la misma configuración del artículo; la diferencia de AUC respecto a la misma semilla del artículo está entre −0,0016 y +0,0001. Los pesos de los modelos cifrados son exactamente los del artículo y reproducen resultados bit a bit. La U-Net de segmentación pulmonar alcanza Dice 0,978 en validación de COVID-QU-Ex. No se documentan en la información disponible detalles de tokens, composición de dataset ni técnicas de ajuste como RLHF o DPO (no aplican a este tipo de modelos).

## Capacidades

- Clasificación de imágenes médicas: tumores cerebrales en resonancia magnética y COVID-19 en radiografía de tórax.
- Segmentación pulmonar en radiografía de tórax mediante U-Net (Dice 0,978 en validación).
- Inferencia sobre datos cifrados con CKKS/TenSEAL (modelos D, D2 y C con normalizaciones plegadas).
- Extracción de características con ResNet-18 congelada para el enfoque de resumen cifrado.
- Modelado de adversario: estimación de la etiqueta diagnóstica a partir del contexto visible no cifrado (Π_ROI) o de la imagen completa.
- Evaluación reproducible: predicciones almacenadas para recalcular las tablas del artículo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo "thinking".

## Casos de uso

- Auditoría de privacidad en inferencia médica cifrada: usar el atacante de contexto para medir cuánta información diagnóstica se filtra cuando solo se cifra el ROI, antes de desplegar un esquema de cifrado parcial en producción.
- Evaluación de esquemas FoveaHE frente a cifrado selectivo: comparar AUC del atacante sobre Π_ROI frente al AUC del modelo legítimo sobre la representación foveada cifrada, con los pesos y predicciones del repositorio.
- Reproducción de resultados académicos: recalcular las tablas II, III, V, VIII y IX del artículo a partir de `results/preds/` y verificar la coherencia con el manifiesto SHA-256.
- Desarrollo de modelos compatibles con CKKS: reutilizar los modelos D/D2 con normalizaciones plegadas como punto de partida para nuevas tareas de clasificación que deban ejecutarse sobre tensores cifrados con TenSEAL.
- Segmentación pulmonar como preprocesado: emplear `lung_unet.pt` para generar máscaras pulmonares en radiografías de tórax antes de aplicar cifrado selectivo o foveado.
- Investigación en privacidad diferencial y homomórfica: usar las métricas de fuga (AUC 0,9759 en RM y 0,9932 en COVID-QU-Ex sobre Π_ROI) como línea base para comparar nuevas defensas.
- Validación de pipelines de descarga y verificación: integrar `python -m boruhatti.modelleri_indir` y la comprobación SHA-256 en flujos de CI para garantizar integridad de artefactos de investigación.

## Benchmarks y rendimiento

Resultados publicados en la model card (AUC macro):

| Dato | Modelo | Entrada | Artículo (5 semillas) | Peso en este repositorio |
|---|---|---|---|---|
| RM cerebral | Atacante de contexto (ResNet-18) | Imagen vista por el servidor en Π_ROI (tumor oculto) | 0,9759 ± 0,0007 | 0,9743 (semilla 0, reentrenado) |
| RM cerebral | Atacante de contexto (ResNet-18) | Imagen completa (sin cifrar) | 0,9843 ± 0,0012 | 0,9842 (semilla 0, reentrenado) |
| COVID-QU-Ex | Atacante de contexto (ResNet-18) | Imagen vista por el servidor en Π_ROI (pulmones ocultos) | 0,9932 ± 0,0001 | 0,9934 (semilla 0, reentrenado) |
| COVID-QU-Ex | Atacante de contexto (ResNet-18) | Imagen completa (sin cifrar) | 0,9966 ± 0,0002 | 0,9967 (semilla 0, reentrenado) |
| RM cerebral | FoveaHE F32_G16 + Model D | Representación foveada cifrada | 0,948 | Pesos del artículo (5 semillas) |
| COVID-QU-Ex | FoveaHE F32_G16 + Model D2 | Representación foveada cifrada | 0,954 | Pesos del artículo (5 semillas) |

Métricas adicionales (precisión, sensibilidad, F1 y matrices de confusión) en `results/tables/metrikler_ozet.md` del repositorio y en la tabla IX del artículo. La U-Net de pulmón alcanza Dice 0,978 en validación de COVID-QU-Ex.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño de los modelos (ResNet-18 ~45 MB en fp32, U-Net del orden de decenas de MB), la inferencia en claro cabe holgadamente en cualquier GPU consumer; el coste dominante en el modo cifrado es el de las operaciones CKKS, no la memoria de los pesos.
- GPU recomendadas: no se especifican en la información disponible. Para inferencia en claro basta una GPU consumer (RTX 3060 o superior); para CKKS conviene GPU con soporte CUDA y suficiente memoria para los tensores cifrados, sin cifras publicadas.
- Cabe en GPU consumer: sí para los modelos en claro; para CKKS no hay datos de consumo de VRAM en la información disponible.
- Opciones de despliegue: PyTorch para los modelos en claro; TenSEAL (CKKS) para los modelos cifrados; el repositorio incluye el script `python -m boruhatti.modelleri_indir` para descarga y verificación. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / referencia | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Btutumlu/roi-leakage` | Suite de CNN médicas + atacante de contexto (CKKS/TenSEAL) | ResNet-18 ~11,7 M; U-Net y modelos D/D2/C sin detallar | No aplica | No disponible | Hugging Face (3,0 GB) y GitHub `Yabgun/roi-leakage` |
| ResNet-18 estándar (torchvision) | CNN de clasificación de imagen | ~11,7 M | No aplica | BSD-3-Clause | Ampliamente disponible |
| U-Net estándar (Ronneberger et al.) | CNN de segmentación | Variable | No aplica | Variable según implementación | Múltiples repositorios |

No se dispone en la información proporcionada de modelos comparables específicos para inferencia médica cifrada con CKKS ni de sus métricas, por lo que la comparación cuantitativa con alternativas equivalentes queda como no disponible.

## Limitaciones y advertencias

- Uso exclusivamente investigador; la model card indica explícitamente que no puede emplearse para decisión clínica.
- Los modelos se entrenaron solo con dos conjuntos de datos (figshare 1512427 para RM cerebral y COVID-QU-Ex para radiografía de tórax); no hay garantía de generalización a otras poblaciones, equipos o protocolos de imagen.
- Para usar con imágenes nuevas deben respetarse las expectativas de entrada documentadas en `docs/GIRDI_SOZLESMESI.md` del repositorio.
- Licencia no declarada en el repositorio: antes de cualquier uso, incluido el comercial o la redistribución, debe consultarse al autor; además, los datasets de origen imponen CC BY 4.0 y CC BY-SA 4.0.
- El atacante de contexto se reentrenó en octubre de 2026 y sus AUC difieren del artículo entre −0,0016 y +0,0001; los pesos cifrados sí son idénticos a los del artículo.
- Los modelos cifrados están acoplados a CKKS/TenSEAL y a la representación foveada concreta (F32_G16); cambiar los parámetros de cifrado o la representación invalida los pesos.
- No hay datos publicados de sesgo, robustez frente a dominio desplazado, latencia ni consumo de VRAM en modo cifrado.
- El repositorio no incluye los datasets; deben descargarse de sus fuentes originales.
- El idioma de la documentación es turco (con resumen en inglés); puede dificultar la integración en equipos no turcohablantes.

## Enlaces

- Hugging Face: https://huggingface.co/Btutumlu/roi-leakage
- Código y reproducción (GitHub): https://github.com/Yabgun/roi-leakage
- Dataset de RM cerebral (figshare 1512427, Cheng et al., PLOS ONE 2015): https://figshare.com/articles/dataset/brain_tumor_dataset/1512427
- Dataset COVID-QU-Ex (Kaggle, Tahir et al., 2021): https://www.kaggle.com/datasets/anasmohammedtahir/covidqu
- TenSEAL (librería CKKS): https://github.com/OpenMined/TenSEAL
