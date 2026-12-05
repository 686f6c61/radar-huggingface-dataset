# asandeistefan/broncho-sim2real

## Resumen

Broncho-sim2real es un modelo de generación de imágenes en espacio de píxeles basado en flow matching con arquitectura U-Net, desarrollado por asandeistefan. Su función es transformar un mapa de profundidad en una imagen RGB con apariencia de broncoscopia real, partiendo de renderizados de cámara simulada derivados de segmentaciones de vía aérea obtenidas por TC. El objetivo es cerrar la brecha sim2real en el dominio de la imagen médica endoscópica: convertir imágenes sintéticas de un simulador en imágenes realistas que puedan usarse para entrenar o validar sistemas de visión.

El modelo se distribuye como pesos PyTorch (checkpoint con pesos EMA, ajustado con TC, época 4 / paso 800) y como exportación ONNX cuantizada a INT8 para inferencia rápida en CUDA. El repositorio ocupa 0,5 GB y la licencia es Apache 2.0. Está diseñado para ejecutarse con rapidez incluso en CPU, lo que facilita su uso en entornos sin GPU dedicada.

Se trata de un modelo de nicho, orientado a investigación en imagen médica y a pipelines de aumento de datos, no a propósito general. La información pública disponible es escasa: no se detallan parámetros totales, composición del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de flow matching en espacio de píxeles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | FP32 (checkpoint PyTorch) e INT8 (exportación ONNX) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El modelo es una U-Net que opera directamente en espacio de píxeles y se entrena con flow matching. La entrada es un mapa de profundidad 2D de tamaño HxW que se codifica como condición; por defecto se interpreta como disparidad estilo BREA (cercano = valor alto) y se normaliza de forma continua al rango [-1, 1]. También admite profundidad métrica derivada de TC (mayor = más lejano), codificada con un perfil BREA congelado de tipo near-bright, codificando a 128 px y redimensionando con interpolación bicúbica. La salida es un tensor RGB de forma (3, H, W) con valores en [0, 1]. El tamaño de salida por defecto es 256 px y debe ser divisible por 16.

El checkpoint liberado corresponde a pesos EMA ajustados con TC en la época 4, paso 800. El repositorio incluye un perfil de profundidad BREA congelado (`brea-depth-profile.json`) usado para codificar la profundidad métrica derivada de TC. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de imagen). La innovación técnica destacable es el uso de flow matching en espacio de píxeles con un solver Euler y un número de pasos configurable (por defecto 30), junto con la exportación INT8 a ONNX para acelerar la inferencia en CUDA.

## Capacidades

- Generación de imágenes RGB de apariencia broncoscópica a partir de mapas de profundidad.
- Conversión sim2real: transforma renderizados sintéticos de vía aérea (derivados de TC) en imágenes realistas.
- Soporte de dos modos de entrada de profundidad: disparidad BREA cruda y profundidad métrica derivada de TC.
- Generación de múltiples muestras por mapa de profundidad (parámetro `--samples`).
- Control del número de pasos de muestreo y del solver (Euler).
- Inferencia en CPU y GPU; exportación ONNX INT8 para CUDA con ONNX Runtime 1.24+.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a su dominio).

## Casos de uso

- Aumento de datos para entrenamiento de sistemas de visión en broncoscopia: generar imágenes realistas a partir de mapas de profundidad sintéticos derivados de TC para ampliar datasets de entrenamiento sin necesidad de capturas reales.
- Validación de algoritmos de reconstrucción 3D y odometría endoscópica: producir pares profundidad-imagen realistas para probar pipelines de SLAM en entornos controlados.
- Simulación de escenarios anatómicos: renderizar vías aéreas a partir de segmentaciones AeroPath y convertirlas en imágenes con apariencia real para entrenamiento de personal o sistemas.
- Investigación en transferencia sim2real: estudiar la brecha entre dominio simulado y real en imagen médica endoscópica usando un modelo entrenado específicamente para ello.
- Prototipado rápido en entornos sin GPU: la inferencia en CPU permite generar imágenes de prueba en estaciones de trabajo convencionales.
- Despliegue en pipelines de investigación con CUDA: la exportación ONNX INT8 permite integrar la generación en flujos de procesamiento por lotes acelerados por GPU (probado en RTX 3090).
- Generación de datasets sintéticos etiquetados: al partir de mapas de profundidad conocidos, las imágenes generadas conservan una correspondencia con la geometría de entrada, útil para tareas supervisadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ONNX INT8 ocupa 98,1 MiB, lo que sugiere un modelo compacto que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU funciona según el autor; la exportación ONNX INT8 se probó en una RTX 3090 con ONNX Runtime 1.24+.
- Cabe en GPU de consumo: sí, según la model card ("any GPU works"); también funciona en CPU, más lento.
- Opciones de despliegue: PyTorch (script `sample.py` y helpers `generate`/`sample_flow`), ONNX Runtime GPU para el checkpoint INT8. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el autor indica que funciona "rápido incluso en CPU" sin dar cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generación sim2real de imágenes broncoscópicas condicionada por profundidad).

## Limitaciones y advertencias

- Código de investigación: el modelo no ha sido evaluado para uso clínico y no debe emplearse para diagnóstico ni decisiones de tratamiento.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos de TC y simulaciones, puede no generalizar a anatomías o condiciones de iluminación no representadas.
- Riesgo de alucinación: como modelo generativo, puede producir imágenes plausibles pero anatómicamente incorrectas; no debe interpretarse la salida como evidencia clínica.
- Limitaciones de contexto o idioma: no aplica en el sentido textual; la resolución de salida por defecto es 256 px y debe ser divisible por 16, lo que limita el detalle.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la advertencia de no uso clínico debe respetarse; el autor no ofrece garantías.
- Caveats para producción: información muy escasa sobre entrenamiento, dataset y métricas; el checkpoint está en época 4 (entrenamiento temprano), lo que puede implicar calidad limitada. Verificar el SHA-256 del ONNX antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/asandeistefan/broncho-sim2real
- Repositorio del proyecto: https://github.com/stefanasandei/broncho-sim2real
