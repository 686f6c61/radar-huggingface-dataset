# eng7mi/solar-soiling-model

## Resumen
`solar-soiling-model` (PanelCNN) es un clasificador de imágenes desarrollado por Abdulaziz Mohammed Alqudimi dentro del proyecto `ai-vision-suite` (fase P4) que determina el estado de un panel fotovoltaico en tres clases: `clean`, `soiled` y `damaged`. Resuelve la priorización inicial de mantenimiento en plantas solares: identificar qué paneles requieren limpieza o inspección técnica a partir de una única fotografía de 128×128 píxeles.

Se trata de una CNN muy compacta, con 304.355 parámetros y una entrada fija de 3×128×128, entrenada exclusivamente sobre un conjunto sintético controlado de 3.600 imágenes generadas por el propio proyecto. Su relevancia radica en que ofrece un artefacto ligero (1,23 MB en PyTorch, 1,22 MB en ONNX) con inferencia de 5,67 ms en ONNX por imagen a resolución completa, lo que permite desplegarlo en dispositivos de borde o en flujos de inspección por lotes.

El modelo se publica con licencia MIT, exportación a ONNX (opset 17, eje de lote dinámico) y soporte de Grad-CAM para explicabilidad, junto con generar recomendaciones de mantenimiento configurables en árabe. Su principal restricción es la brecha de dominio entre datos sintéticos y fotografías reales de campo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN: 3 bloques convolucionales (32/64/128 canales; cada bloque [Conv3x3 → BatchNorm → ReLU]×2 → MaxPool) → GlobalAvgPool → FC(128) → 3 clases |
| Parámetros totales | 304.355 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada fija 3×128×128) |
| Tipos de cuantización | No disponible (se ofrecen pesos PyTorch en fp32 y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Árabe (ar) y inglés (en) para las recomendaciones generadas por configuración y la interfaz |
| Licencia | MIT (el README en árabe cita CC BY 4.0 para los datos sintéticos derivados; las etiquetas de Hugging Face y la sección de licencia declaran MIT) |
| Formato de pesos | PyTorch (`model.pt`, 1,23 MB), ONNX (`model.onnx`, opset 17, 1,22 MB), además de `config.json` (constantes de normalización) y `labels.json` (`{"0": "clean", "1": "soiled", "2": "damaged"}`) |

## Arquitectura y entrenamiento
PanelCNN es una red convolucional pequeña de tres bloques. Cada bloque aplica dos pares Conv3x3 + BatchNorm + ReLU seguidos de una capa MaxPool, con 32, 64 y 128 canales respectivamente. La salida pasa por un GlobalAvgPool, una capa totalmente conectada de 128 unidades y una capa final de 3 clases. El límite de especificación del proyecto era de 1,5 millones de parámetros y el modelo final se queda en 304.355.

El entrenamiento se realizó exclusivamente con datos sintéticos generados por `src/solar_soiling/generator.py`: 3.600 imágenes de 128×128 (1.200 por clase) con partición estratificada 70/15/15 (2.520/540/540). El generador dibuja paneles fotovoltaicos con red de celdas y líneas de recogida plateadas, con iluminaciones de mañana, mediodía, atardecer y nublado, e inclinaciones de perspectiva. La clase `soiled` añade películas de polvo (transparencia del 5 al 40 %), excrementos de aves y hojas; la clase `damaged` añade grietas ramificadas, marcas de caracol y quemaduras de punto caliente. Todas las imágenes incluyen suelos de contraste obligatorios. Semilla 42, versión 1.0, del 29 de diciembre. No se documenta uso de RLHF, DPO ni entrenamiento con imágenes reales.

## Capacidades
- Clasificación de imagen en tres clases: panel limpio, con suciedad y dañado.
- Explicabilidad mediante mapas de activación Grad-CAM orientados a revisión humana.
- Recomendaciones de mantenimiento configurables en árabe según la clase predicha y la confianza (dañado → inspección técnica urgente; sucio → programar limpieza priorizada por confianza; limpio → sin acción).
- Exportación ONNX con eje de lote dinámico, equivalente numéricamente a la versión PyTorch (diferencia máxima 5,07e-07 frente a tolerancia de 1e-3).
- Interfaz de demostración en Streamlit en árabe (`apps/app.py`).
- Inferencia directa mediante ONNX o PyTorch (`src/solar_soiling/inference.py`).
- No es un modelo de lenguaje: no hay generación de texto libre, tool calling ni razonamiento multi-paso. Las etiquetas de salida son las tres clases fijas.

## Casos de uso
- Triaje de mantenimiento en plantas fotovoltaicas: el operador fotografía cada panel o string y el modelo etiqueta el estado en 5,67 ms (ONNX, lote 1), lo que permite procesar lotes completos de inspección sin cuello de botella.
- Priorización de limpieza: al separar `soiled` de `clean` con una precisión global del 97,04 %, el sistema puede ordenar las labores de limpieza por confianza de predicción, concentrando recursos en los paneles con mayor probabilidad de pérdida de rendimiento.
- Detección de daños para inspección técnica: la clase `damaged` alcanza un recall de 0,9722, por encima del objetivo de 0,96 fijado por el proyecto, de modo que actúa como filtro previo a una revisión humana obligatoria.
- Despliegue en dron o dispositivo de borde: el modelo ocupa 1,22 MB en ONNX y trabaja sobre entradas de 128×128, tamaño compatible con cámaras de bajo coste y con ejecución en CPU sin GPU.
- Aplicación de campo con interfaz árabe: el tanto por ciento de acierto se acompaña de una recomendación en árabe generada por configuración, lo que facilita su uso por equipos técnicos no angloparlantes.
- Base para ajuste fino con datos reales: al estar publicado el código del generador y las métricas sin procesar, un equipo puede reentrenar la misma arquitectura sobre fotografías reales etiquetadas de su planta y conservar el formato de salida de tres clases.
- Módulo de evaluación comparativa en investigación: su coste computacional mínimo permite usarlo como línea base en estudios sobre detección de suciedad o daño en paneles solares.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`), medidos sobre el conjunto de prueba de 540 imágenes de `eng7mi/solar-soiling-dataset`:

| Métrica | Valor | Objetivo del proyecto |
|---|---|---|
| Exactitud en prueba | 0,9704 | 0,98 (no cumplido) |
| Macro-F1 en prueba | 0,9704 | No disponible |
| Recall de la clase `damaged` | 0,9722 | ≥ 0,96 (cumplido) |
| Mejor macro-F1 en validación (selección de modelo) | 0,9778 | No disponible |
| Latencia de inferencia (128 px, lote 1) | 5,67 ms ONNX / 12,26 ms PyTorch | No disponible |
| Equivalencia ONNX frente a PyTorch | 5,07e-07 (tolerancia 1e-3) | 1e-3 |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 304.355 parámetros en fp32 (1,23 MB de pesos) el modelo cabe holgadamente en cualquier GPU, CPU o incluso en memoria de un dispositivo embebido.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es sobrada para una entrada de 3×128×128. El modelo está pensado para ejecución en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual, incluido hardware integrado.
- Opciones de despliegue: PyTorch (`model.pt`) y ONNX Runtime (opset 17, con eje de lote dinámico); el despliegue de referencia es la aplicación Streamlit del repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje).
- Latencia y throughput: 5,67 ms por imagen en ONNX y 12,26 ms en PyTorch, medidos con lote de tamaño 1 a 128×128; el throughput no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto/tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eng7mi/solar-soiling-model` (PanelCNN) | 304.355 | 3×128×128 | Clasificación en 3 clases (clean/soiled/damaged) | MIT | Hugging Face, PyTorch y ONNX |
| Alternativas de clasificación de defectos en placas solares | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible modelos comparables de la misma categoría con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias
- Brecha de dominio: el modelo se entrenó solo con imágenes sintéticas y las comprobaciones cualitativas sobre fotos reales (Wikimedia) muestran una diferencia de distribución clara. Es imprescindible un ajuste fino con datos de campo etiquetados antes de usarlo en decisiones operativas.
- Sensibilidad a transformaciones: la exactitud cae con desenfoque fuerte (σ ≥ 1,0) y con rotaciones superiores a 5-10 grados; se recomienda capturar las imágenes alineadas con el panel.
- Desequilibrio de errores: la mayor confusión se produce entre `soiled` y `clean` en casos de polvo ligero en el límite de la decisión.
- Alucinación: no aplica como modelo generativo, pero sí existe riesgo de falsos negativos y positivos en la clasificación; no debe usarse como herramienta de certificación de seguridad ni como diagnóstico definitivo. Una etiqueta `damaged` es un indicador para revisión técnica humana.
- Interpretabilidad: los mapas Grad-CAM son cualitativos y solo sirven de apoyo a la revisión humana.
- Licencia: la etiqueta de Hugging Face y la sección de licencia del README en inglés declaran MIT, mientras que el README en árabe cita CC BY 4.0 para los datos sintéticos derivados y remite a `LICENSES.md`. Conviene verificar el archivo antes de distribuir el modelo comercialmente.
- Idiomas: la salida textual se limita a árabe e inglés; las etiquetas de clase son fijas y no admiten traducción dinámica.
- Datos de benchmarks sin verificar: la model-index marca las métricas como `verified: false`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/eng7mi/solar-soiling-model
- Dataset asociado: https://huggingface.co/eng7mi/solar-soiling-dataset
- Repositorio de código del proyecto: https://github.com/Alqudimi/ai-vision-suite
- Documentación de evaluación citada por el autor: `docs/EVALUATION.md` y carpeta `metrics/` del repositorio
- Artículo o paper: no disponible
