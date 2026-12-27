# a1233646/BasisFlow

## Resumen

BasisFlow es un método de destilación para modelos de generación de imágenes por flow matching, publicado con los pesos de sus estudiantes destilados a partir de SANA-1.6B (Efficient-Large-Model/Sana_1600M_1024px_BF16_diffusers). Lo desarrolla el equipo de Yunxiang Liu y colaboradores, y el repositorio de Hugging Face lo publica el usuario a1233646. El problema que resuelve es la reducción del número de evaluaciones de red (NFE) necesarias para generar una imagen 1024×1024: los estudiantes generan imágenes en 4 o en 1 evaluación, sin classifier-free guidance, frente a las decenas de pasos típicas de un modelo de difusión estándar.

La idea técnica es que, a lo largo de la trayectoria de muestreo de un profesor, la velocidad se puede expresar como su valor inicial más unas pocas funciones del tiempo compartidas por todas las muestras. BasisFlow destila de SANA-1.6B los coeficientes por muestra de esa expansión: en cada evaluación el estudiante predice la velocidad inicial y cuatro campos de coeficientes, y una base temporal congelada (fijada a partir de 5.000 trayectorias del profesor) integra la velocidad en forma cerrada hasta el siguiente estado.

Es relevante ahora porque ofrece una vía de aceleración de un modelo de flow matching concreto (SANA) mediante adaptadores LoRA de rango 256, sin necesidad de reentrenar el modelo base, y con el código, la base temporal y los pesos publicados bajo licencia MIT. El repositorio ocupa 1,1 GB y contiene dos archivos de pesos de 547 MB cada uno más la base temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre SANA-1.6B con adaptadores LoRA (rango 256) y una cabeza de trayectoria; base temporal global congelada de cuatro funciones |
| Parametros totales | No disponible como cifra propia; el modelo base es SANA-1.6B y los adaptadores se distribuyen en archivos de 547 MB (rango 256) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image); no disponible la longitud máxima de prompt |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; el modelo base se ofrece en BF16) |
| Idiomas soportados | No disponible (el prompt de texto se procesa con el codificador Gemma-2 del modelo base) |
| Licencia | MIT para los pesos (requiere además la licencia Apache-2.0 de SANA-1.6B y los Gemma Terms of Use del codificador de texto) |
| Formato de pesos | safetensors (adaptadores LoRA y cabeza de trayectoria) más `pca_basis.npz` con la base temporal |

## Arquitectura y entrenamiento

BasisFlow parte de SANA-1.6B, un modelo de flow matching para text-to-image, y no modifica sus pesos: le añade adaptadores LoRA de rango 256 y una cabeza de trayectoria que predice la velocidad inicial y cuatro campos de coeficientes. La base temporal global (cuatro funciones de tiempo) se fija previamente mediante un PCA ajustado sobre 5.000 trayectorias del profesor SANA-1.6B, y se guarda en `pca_basis.npz`. Durante el muestreo, esa base integra en forma cerrada la velocidad hasta el siguiente estado, de modo que la red solo se evalúa una o cuatro veces en lugar de en muchos pasos. El sampler verifica el hash de la base con el que se entrenaron los pesos.

El entrenamiento de destilación se realizó con 12.000 actualizaciones del estudiante y 18.000 del discriminador, en un esquema adversario, y se publican los pesos EMA. Hay una diferencia documentada entre variantes: los pesos de 4 NFE se entrenaron con una receta anterior (las primeras 4.000 actualizaciones fueron de un paso y se añadió una pérdida de guía intragénero), por lo que sus resultados no tienen por qué coincidir con las tablas del artículo; la receta de los pesos de 1 NFE sí coincide con la descrita en el artículo. No se indica el número de tokens de imagen utilizados para el ajuste de la base, ni detalles del conjunto de datos de entrenamiento más allá del profesor y las trayectorias.

## Capacidades

- Generación de texto a imagen a 1024×1024 píxeles en 4 o 1 evaluaciones de red (NFE), sin classifier-free guidance.
- Destilación de flow matching mediante representación temporal de base global; no es un modelo desde cero, sino adaptadores sobre SANA-1.6B.
- Inferencia rápida en pocos pasos (few-step) gracias a la integración en forma cerrada de la base temporal.
- Uso condicionado por prompt de texto a través del codificador Gemma-2 del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.
- Capacidades multilingües: no disponibles en la información; dependen del codificador de texto del modelo base.

## Casos de uso

- Generación de imágenes rápida en producción: con 1 o 4 NFE y sin CFG, el coste de generación por imagen es varias veces menor que el de un muestreo de difusión mult paso, lo que permite servir peticiones de texto a imagen 1024×1024 con menor gasto de GPU y menor latencia.
- Prototipado de pipelines de generación: usar el estudiante de 4 NFE para iterar prompts y estilos con coste reducido, y reservar el modelo base SANA-1.6B para la versión final.
- Aplicaciones interactivas de edición por prompt: la baja latencia de 1 o 4 evaluaciones hace viable un ciclo de generar y corregir prompt en una interfaz web o de diseño, donde cada regeneración cuesta solo una pasada por la red.
- Investigación en destilación de flow matching: el repositorio incluye la base temporal (`pca_basis.npz`) y el código de evaluación, por lo que sirve para reproducir el método y comparar otras recetas de destilación sobre el mismo profesor.
- Generación en entornos con presupuesto de cómputo ajustado: al reducir el número de pasos, el modelo puede ejecutarse en GPUs de gama media o en modo de lotes pequeños sin incumplir tiempos de respuesta, aunque no se aportan cifras de VRAM ni de rendimiento.
- Investigación académica sobre bases temporales globales: la base de cuatro funciones ajustada con 5.000 trayectorias permite estudiar cuánta información de la trayectoria del profesor captura una expansión de bajo orden, y reutilizarla para otros estudiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; como referencia, el modelo base SANA-1.6B se distribuye en BF16 y los adaptadores añaden 547 MB por archivo de pesos.
- GPU recomendadas: no disponible; no se indica hardware de entrenamiento ni de inferencia en la información.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del modelo base y la ausencia de datos de VRAM impiden confirmarlo.
- Opciones de despliegue: el uso documentado es con el código del repositorio Basis-Flow (script `evaluation.py` con tareas `sana_4step` y `sana_1step`) y la librería `sana`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se indica el número de evaluaciones de red (1 o 4 NFE) y la resolución de salida de 1024×1024.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparativas con otros modelos de pocos pasos ni datos de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| BasisFlow (4 NFE / 1 NFE) | Adaptadores sobre SANA-1.6B (547 MB por archivo) | 4 o 1 NFE, 1024×1024, sin CFG | MIT (+ Apache-2.0 del base, Gemma Terms del codificador) | Hugging Face, 0 descargas, 1 like |
| SANA-1.6B (base) | 1.600 M | Muestreo estándar de flow matching, 1024×1024 | Apache-2.0 (modelo), Gemma Terms (codificador) | Hugging Face |
| Alternativas de pocos pasos | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos de 4 NFE no coinciden con la receta del artículo: las primeras 4.000 actualizaciones fueron de un paso y se añadió una pérdida de guía intragénero, por lo que sus resultados no tienen por qué coincidir con las tablas publicadas.
- El modelo no es autónomo: requiere descargar SANA-1.6B (`Efficient-Large-Model/Sana_1600M_1024px_BF16_diffusers`) y el código del repositorio Basis-Flow; sin ellos los archivos de adaptadores no son utilizables.
- La base temporal (`pca_basis.npz`) está asociada a un hash que el sampler comprueba; utilizar otra base o una versión distinta del profesor invalida el muestreo.
- Licencias acumuladas: MIT para los adaptadores, Apache-2.0 para SANA-1.6B y Gemma Terms of Use para el codificador de texto Gemma-2; el uso comercial debe cumplir las tres.
- No se documentan sesgos, tasas de alucinación, idiomas soportados ni límites de longitud de prompt; no disponibles en la información.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso amplio en producción.
- No se aportan cifras de VRAM, latencia ni throughput, de modo que el despliegue real debe medirse antes de comprometerlo a producción.
- Los pesos son adaptadores LoRA de rango 256 con una cabeza de trayectoria; no se ofrece una versión fusionada, por lo que el rendimiento depende de que el codigo cargue correctamente adaptadores y cabeza.

## Enlaces

- Hugging Face: https://huggingface.co/a1233646/BasisFlow
- Paper: https://arxiv.org/abs/2612.12152
- Código: https://github.com/iClaude1998/Basis-Flow
- Página del proyecto: https://iclaude1998.github.io/Basis-Flow/
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_1600M_1024px_BF16_diffusers
