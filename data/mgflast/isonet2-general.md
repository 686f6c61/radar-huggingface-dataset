# mgflast/isonet2-general

## Resumen

IsoNet2 General es una red neuronal entrenada para el denoising y la corrección del missing-wedge en tomogramas de crio-tomografía electrónica (cryo-ET). El modelo lo desarrolla el usuario mgflast y se publica en Hugging Face con el identificador mgflast/isonet2-general, pesando 0,1 GB en el repositorio.

Se trata de un único juego de pesos "general" de IsoNet2, entrenado sobre 35.478 pares de cubos even/odd procedentes de 1.684 tomogramas de 42 conjuntos de datos reconstruidos con Warp a 10 Å/píxel. Su relevancia principal es de tipo práctico: permite aplicar denoising y recuperación de información en el missing-wedge sin necesidad de entrenar una red propia por conjunto de datos, lo que ahorra tiempo de entrenamiento y elimina la dependencia de datos etiquetados específicos del experimento.

El modelo está pensado para integrarse en el flujo de trabajo de IsoNet2 (probado con la versión v2.1.0) y de la herramienta easymode. No es un modelo de lenguaje: su dominio es el procesado de imágenes 3D de microscopía, y las etiquetas de Hugging Face del repositorio son cryo-et, denoising y missing-wedge.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 3D de tipo U-Net (`unet-medium`) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); tamaño de cubo de entrada 96³ vóxeles |
| Tipos de cuantización | No disponible; los pesos se distribuyen en el formato nativo de PyTorch (`.pt`) |
| Idiomas soportados | No aplica (modelo de procesado de imágenes) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`), archivo `isonet2_general_unet-medium_96_10A.pt` |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D de tamaño "medium" que opera sobre cubos de 96 vóxeles cúbicos. El entrenamiento se realizó con el método `isonet2-n2n` (aprendizaje noise-to-noise a partir de pares de tomogramas even/odd), con `CTF_mode` desactivado, función de pérdida L2, un peso de missing-wedge `mw_weight` de 200 y 20 épocas optimizadas con el optimizador Muon. El conjunto de entrenamiento consta de 35.478 pares de cubos extraídos de 1.684 tomogramas pertenecientes a 42 conjuntos de datos distintos, todos reconstruidos con Warp a una resolución de 10 Å/píxel.

La innovación destacable es doble: por un lado, el esquema n2n permite entrenar sin ground truth limpio, aprovechando la diferencia estadística entre los dos subvolúmenes independientes (even/odd) del tomograma; por otro, el entrenamiento sobre 42 conjuntos heterogéneos produce pesos de propósito general que responden directamente al problema del missing-wedge típico de la cryo-ET. El modelo está diseñado para tomogramas reconstruidos a aproximadamente 10 Å/píxel, que es la resolución de entrenamiento. No se ha indicado en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, ya que no son aplicables a este tipo de red.

## Capacidades

- Denoising de tomogramas de cryo-ET en 3D, reduciendo ruido de forma consistente sobre volúmenes reconstruidos a ~10 Å/píxel.
- Corrección del missing-wedge: rellena las cuñas de información ausentes debidas al rango de ángulo limitado de la adquisición tilteada.
- Funciona con pares even/odd de forma preferente; admite un único tomograma completo introducido duplicado en las dos columnas half-map del archivo STAR de entrada.
- Capacidad de generalización: pesos entrenados sobre 42 conjuntos de datos, lo que permite usarlos sin reentrenar en nuevos tomogramas.
- Integración directa en pipelines de IsoNet2 (v2.1.0 probado) mediante `isonet.py predict`.
- Compatibilidad prevista con la herramienta easymode.
- Soporte GPU mediante el parámetro `--gpuID` (perfil multi-GPU no especificado).
- No dispone de capacidades de generación de texto, tool calling, agentes, visión genérica ni multilingüismo: su dominio es estrictamente el procesado de imágenes 3D de microscopía.

## Casos de uso

- Mejora visual de tomogramas de cryo-ET recién reconstruidos con Warp: se aplica `isonet.py predict` sobre el archivo STAR de tomogramas y se obtiene un volumen con menos ruido antes de la segmentación manual o con programas como IMOD.
- Recuperación de densidad en regiones ausentes por missing-wedge: en tomogramas adquiridos con rango de tilt limitado (típicamente ±60°), el modelo rellena las cuñas para facilitar el trazado de membranas y filamentos que de otro modo aparecerían interrumpidos.
- Pipeline de procesado automatizado en un servicio de microscopía: al ser unos pesos generales no requiere entrenamiento por proyecto, por lo que se puede encadenar tras la reconstrucción en Warp y antes del picking y la subtomogram averaging.
- Prototipado rápido en investigación: investigadores que necesitan evaluar hipótesis sobre estructuras en un tomograma nuevo pueden aplicar los pesos generales sin dedicar horas de GPU a entrenar una red específica del dataset.
- Integración con easymode: flujo de trabajo pensado por el autor para usar el modelo junto con la herramienta easymode en tareas de picking y procesado asociadas.
- Preprocesado para segmentación y medición morfológica: al mejorar el contraste y reducir el ruido, facilita la segmentación semiautomática de membranas, cilindros y complejos macromoleculares antes de medir dimensiones.
- Uso en docencia y formación: ejemplo didáctico para enseñar aprendizado n2n y corrección de missing-wedge sobre datos reales sin necesidad de disponer de ground truth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas de PSNR, SSIM, resolución ni comparaciones numéricas frente a otras redes de denoising de cryo-ET.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 0,1 GB y la entrada es un cubo de 96³ vóxeles, por lo que el modelo es ligero. No se especifica VRAM mínima en la documentación disponible.
- GPU recomendadas: no hay lista de modelos recomendados; el script admite `--gpuID` para seleccionar CUDA device. Por el tamaño de pesos, cualquier GPU NVIDIA con al menos unos pocos GB de VRAM debería ser suficiente en principio, aunque no está confirmado por el autor.
- Cabe en GPU de consumo (RTX 3090, RTX 4090, etc.) con alta probabilidad por el tamaño del modelo, aunque no se ha documentado la provisión de memoria exacta.
- Opciones de despliegue: ejecución directa con el repositorio IsoNet2 (`isonet.py predict`, probado con v2.1.0) sobre archivos STAR; integración con easymode.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / pesos | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IsoNet2 General (este) | U-Net 3D para cryo-ET denoising y missing-wedge | 0,1 GB en repo, parámetros no disponibles | Cubos 96³ a 10 Å/píxel | No disponible | Hugging Face (mgflast/isonet2-general) y GitHub IsoNet2 |
| IsoNet (v1) | Red de denoising y missing-wedge para cryo-ET | No disponible | No disponible | No disponible | Repositorio público del proyecto IsoNet |
| TomoNet / otras redes de denoising en cryo-ET | Redes CNN variadas | No disponible | No disponible | No disponible | Diversas publicaciones y repositorios |

No se dispone de datos numéricos en la información proporcionada para establecer comparaciones cuantitativas frente a IsoNet u otras alternativas; los tres modelos se mueven en la misma categoría de denoising y corrección de missing-wedge en cryo-ET, pero las comparaciones publicadas no están incluidas aquí.

## Limitaciones y advertencias

- El autor advierte explícitamente de que las características rellenadas por la red deben comprobarse contra el tomograma original; en un tomograma de prueba de cilios, la red dibujó extremos cerrados en túbulos que probablemente no son reales (artefactos de alucinación en el sentido de generar estructura inexistente).
- La resolución de entrenamiento es de 10 Å/píxel. El uso con tomogramas a resoluciones significativamente distintas no está validado y puede degradar la calidad del resultado.
- La corrección del missing-wedge es una reconstrucción inferida, no una medida directa, por lo que no debe usarse como única evidencia para afirmar la existencia de una estructura en la cuña ausente.
- Licencia no indicada: no se puede garantizar el uso comercial ni la redistribución de los pesos. El autor pide citar el artículo de IsoNet2 si se usan los pesos, lo que sugiere interés en atribución, aunque no consta licencia formal.
- El modelo se ha probado con IsoNet2 v2.1.0; otras versiones pueden presentar incompatibilidades de formato o de flujo de preprocesado.
- No dispone de soporte documentado para tomogramas con CTF corregido mediante métodos distintos a los usados en el entrenamiento (CTF_mode fue None durante el entrenamiento).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: la comunidad de usuarios y la validación externa son todavía muy limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mgflast/isonet2-general
- Repositorio IsoNet2 (GitHub): https://github.com/IsoNet-cryoET/IsoNet2
- Repositorio easymode (GitHub): https://github.com/mgflast/easymode
