# leogaudin/scratch-removal-mlx

## Resumen

`leogaudin/scratch-removal-mlx` es un paquete de pesos en formato MLX que agrupa dos redes neuronales complementarias para la restauración de fotografías antiguas: un detector de arañazos y grietas basado en el detector de Microsoft Research del proyecto "Bringing Old Photos Back to Life", y un modelo de inpainting LaMa (big-lama) de Samsung Research que rellena las zonas dañadas detectadas. El autor, leogaudin, lo publica como parte del proyecto OpenRestore, una herramienta de restauración fotográfica orientada a macOS que aprovecha el framework MLX de Apple para ejecutar inferencia en silicio Apple.

El repositorio ocupa 0,2 GB y contiene los pesos en float16 con canales en último eje y las capas de normalización por lotes plegadas en las convoluciones previas, lo que reduce el coste computacional sin pérdida apreciable de fidelidad: la diferencia media frente a los modelos originales en 32 bits es de 0,0002 para el detector y 0,0003 para el rellenador. La pipeline declarada es `image-to-image` y la librería es MLX, por lo que su uso está pensado para equipos con chip Apple (M1 en adelante) mediante el runtime de MLX.

Su relevancia radica en que empaqueta en un único archivo dos modelos que normalmente se distribuyen por separado y en formatos pesados (PyTorch), ofreciendo una alternativa ligera y nativa para macOS. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks ni evaluación cuantitativa de la calidad de restauración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes convolucionales: detector de arañazos (Bringing Old Photos Back to Life) y rellenador LaMa (big-lama) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | float16 (pesos empaquetados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT (detector, Microsoft) y Apache-2.0 (LaMa, Samsung Research); licencia combinada `mit-and-apache-2.0` |
| Formato de pesos | MLX (float16, channels last, batch norm plegada en convoluciones) |

## Arquitectura y entrenamiento

El paquete contiene dos subredes independientes dentro del mismo archivo de pesos. La primera, bajo el prefijo `detector.*`, es el detector de arañazos del proyecto "Bringing Old Photos Back to Life" de Microsoft Research, una red convolucional que produce una máscara de probabilidad de daño. La segunda, bajo `fill.*`, es LaMa (big-lama) de Samsung Research, una red de inpainting basada en convoluciones con campos receptivos grandes (fast Fourier convolutions en la implementación original) que rellena las regiones enmascaradas.

El proceso de inferencia documentado ejecuta el detector a dos resoluciones (256 y 512 píxeles en el lado corto) y solo marca un arañazo cuando ambas resoluciones superan el 90 % de confianza. Este doble paso reduce los falsos positivos que aparecen cuando se usa una sola escala, donde el detector tiende a marcar gafas, cables y bordes de ropa. Los pesos se convirtieron a float16 con canales en último eje y batch norm plegada, con una diferencia media de 0,0002 (detector) y 0,0003 (rellenador) frente a los modelos originales en 32 bits.

No se documentan datos de entrenamiento, número de tokens (no aplica), composición del dataset ni técnicas de ajuste como RLHF o DPO. El script de conversión está en `scripts/convert_scratch_models.py` del repositorio OpenRestore, y el código Swift de integración en `OpenRestoreKit/Sources/Scratches`.

## Capacidades

- Detección de arañazos y grietas en fotografías antiguas mediante máscara de probabilidad a dos escalas (256 y 512 píxeles en el lado corto).
- Relleno (inpainting) de las regiones dañadas detectadas mediante LaMa.
- Procesamiento de imagen a imagen (`image-to-image`) con pesos en float16 optimizados para MLX.
- Ejecución nativa en macOS sobre silicio Apple mediante el framework MLX.
- Integración con el ecosistema OpenRestore (script de conversión en Python y código Swift en OpenRestoreKit).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente de imagen).
- No se documenta soporte de visión general, audio ni modo de razonamiento.

## Casos de uso

- Restauración de archivo fotográfico familiar: el detector identifica arañazos y grietas en escaneos de fotos antiguas y LaMa rellena las zonas dañadas, permitiendo digitalizar colecciones con daño físico sin retoque manual.
- Digitalización de fondos históricos en instituciones: aplicar el pipeline a lotes de negativos y copias en papel para reducir el trabajo de restauración manual antes de catalogar.
- Herramienta de escritorio en macOS: integrar el paquete en una aplicación Swift mediante OpenRestoreKit para ofrecer restauración local sin subir imágenes a la nube.
- Preprocesado en pipelines de visión por computador: eliminar arañazos antes de aplicar OCR o reconocimiento facial sobre fotografías antiguas, mejorando la calidad de la entrada.
- Restauración de fotogramas de cine o vídeo antiguo: procesar fotogramas individuales para atenuar rayas y grietas en material fílmico digitalizado.
- Prototipado e investigación en restauración de imagen: servir como referencia reproducible en MLX para comparar detectores y rellenadores en un entorno ligero.
- Edición fotográfica semiautomática: generar máscaras de daño que el usuario pueda revisar y ajustar antes de aplicar el inpainting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cuantitativa documentada es la fidelidad de la conversión a float16: diferencia media de 0,0002 para el detector y 0,0003 para el rellenador frente a los modelos originales en 32 bits (escala 0-1).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,2 GB en disco, por lo que la huella en memoria es reducida y compatible con equipos de consumo.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3 y superiores) con soporte de MLX; no se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no se especifica el mínimo de RAM.
- Opciones de despliegue: runtime MLX en macOS; integración vía OpenRestoreKit (Swift); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `leogaudin/scratch-removal-mlx` | Detector de arañazos + LaMa en MLX | no disponible | no aplica | MIT + Apache-2.0 | Hugging Face (MLX) |
| Bringing Old Photos Back to Life (Microsoft) | Detector + restauración en PyTorch | no disponible | no aplica | MIT | GitHub |
| LaMa / big-lama (Samsung Research) | Inpainting en PyTorch | no disponible | no aplica | Apache-2.0 | GitHub |
| OpenRestore | Aplicación de restauración en macOS | no aplica | no aplica | no disponible | GitHub |

La diferencia principal frente a los modelos originales es el empaquetado en un único archivo MLX en float16 con batch norm plegada y el pipeline de doble escala con umbral del 90 %, que no está documentado en las versiones originales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el detector puede marcar falsos positivos en gafas, cables y bordes de ropa si se ejecuta a una sola escala; el pipeline de dos escalas mitiga este problema pero no lo elimina.
- Riesgo de alucinación: en inpainting, LaMa puede generar contenido plausible pero incorrecto en las zonas rellenadas, especialmente en áreas grandes o con textura compleja.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); no se documenta la resolución máxima de entrada ni el comportamiento con imágenes de muy alta resolución.
- Restricciones de licencia: el paquete combina MIT (detector) y Apache-2.0 (LaMa); ambas permiten uso comercial con atribución y avisos de licencia, pero es necesario conservar ambos textos en el archivo `LICENSE`.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes, no se han publicado benchmarks de calidad de restauración y no se documenta el número de parámetros ni los requisitos mínimos de memoria; conviene validar la calidad en el caso de uso concreto antes de desplegarlo.
- Dependencia de plataforma: requiere MLX y, por tanto, macOS con Apple Silicon; no hay versión documentada para Linux, Windows o GPU NVIDIA.
- No se documenta el pipeline completo de OpenRestore ni cómo se combinan detector y rellenador fuera del código Swift de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/leogaudin/scratch-removal-mlx
- Repositorio OpenRestore: https://github.com/leogaudin/openrestore
- Bringing Old Photos Back to Life (Microsoft): https://github.com/microsoft/Bringing-Old-Photos-Back-to-Life
- LaMa (Samsung Research): https://github.com/advimman/lama
