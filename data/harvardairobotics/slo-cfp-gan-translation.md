# harvardairobotics/SLO-CFP-GAN-Translation

## Resumen

SLO-CFP-GAN-Translation es un conjunto de pesos preentrenados de CycleGAN para traducir imágenes de fondo de ojo entre dos modalidades de imagen retiniana: oftalmoscopia láser de barrido (SLO) y fotografía de fondo de ojo en color (CFP). Lo publica el grupo Harvard AI Robotics (autor `harvardairobotics` en Hugging Face) y proviene del trabajo de Majid, Zebardast y Wang publicado en *Translational Vision Science & Technology* (2025), centrado en el uso de inteligencia artificial generativa para mejorar el cribado de glaucoma mediante deep learning.

El modelo resuelve un problema de dominio clínico: los modelos de cribado de glaucoma suelen entrenarse con fotografías CFP, mientras que muchos equipos adquieren imágenes SLO, de aspecto y contraste distintos. La traducción entre modalidades permite homogeneizar los datos o aumentarlos sin requerir nuevas capturas. Es relevante porque ofrece pesos listos para usar de un artículo revisado por pares en un ámbito, la oftalmología, donde la escasez de datos etiquetados es una limitación habitual.

El repositorio ocupa aproximadamente 0,1 GB y contiene cuatro ficheros de estado en PyTorch (`.pth`): dos generadores y dos discriminadores. No se proporcionan datos sobre arquitectura interna, número de parámetros, resolución de entrada ni licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CycleGAN (image-to-image no supervisado; generadores y discriminadores) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (etiqueta del repositorio; relevante para metadatos, no para la tarea) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pth` (`1_net_G_A.pth`, `1_net_G_B.pth`, `1_net_D_A.pth`, `1_net_D_B.pth`) |

## Arquitectura y entrenamiento

Los ficheros distribuidos corresponden a una CycleGAN estándar: dos generadores, uno para la dirección A→B y otro para B→A, y dos discriminadores, uno por dominio. CycleGAN aprende traducciones no supervisadas mediante pérdida adversarial y consistencia de ciclo, lo que encaja con el escenario clínico donde no existe correspondencia perfecta entre una imagen SLO y una CFP del mismo ojo. El repositorio no detalla el backbone (por ejemplo, ResNet generador o PatchGAN discriminador), la resolución de parche, el número de épocas, el tamaño del conjunto de entrenamiento ni si se usó alguna regularización adicional como identidad o percepción.

La ficha del modelo tampoco documenta el origen de los datos de entrenamiento ni detalles del protocolo experimental del artículo asociado. La única referencia técnica disponible es la cita a Majid, Zebardast y Wang (2025), *Translational Vision Science & Technology*, 14(11), 36.

## Capacidades

- Traducción de imágenes SLO a CFP (generador A→B) y de CFP a SLO (generador B→A).
- Generación de imágenes de dominio retiniano sintéticas para aumento de datos en pipelines de entrenamiento.
- Procesamiento de imágenes oftalmológicas de fondo de ojo orientadas a glaucoma.
- Salida en formato de imagen en color compatible con el pipeline `image-to-image` de Hugging Face.
- No dispone de soporte de prompt, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- Homogeneización de cohortes multimodal: si un estudio combina imágenes SLO de un centro con CFP de otro, los generadores permiten llevar todas las imágenes a un dominio común antes de entrenar un clasificador de glaucoma.
- Aumento de datos para cribado: a partir de un conjunto limitado de CFP etiquetadas, se generan versiones SLO para entrenar modelos más robustos a variaciones de adquisición.
- Adaptación de dominio de modelos existentes: modelos ya entrenados en CFP pueden aplicarse a nuevas imágenes SLO tras traducirlas, evitando reentrenamientos costosos.
- Validación cruzada entre dispositivos: el generador B→A ayuda a comprobar si un clasificador mantiene rendimiento cuando se le presenta la modalidad inversa.
- Investigación en oftalmología computacional: análisis de diferencias estructurales entre modalidades y estudio de artefactos inducidos por la traducción.
- Prototipado académico: base para experimentos de CycleGAN en fondo de ojo con pesos iniciales ya entrenados en el dominio retiniano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas de calidad de traducción (por ejemplo, FID, SSIM o PSNR) ni resultados de cribado aguas abajo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Para una CycleGAN a resolución de parche típica (256×256) suele ser viable en GPU consumer de 8 GB o menos, pero el dato no está confirmado.
- GPU recomendadas: no disponible. Por tamaño del repositorio (0,1 GB), cabe esperar que quepa en GPUs como RTX 3060, RTX 4090 o incluso en CPU con latencia mayor.
- Cabe en GPU consumer: probablemente sí; sin confirmación oficial.
- Opciones de despliegue: los pesos son `.pth` de PyTorch, por lo que la inferencia requiere un script de PyTorch/`torchvision` que instancie los generadores. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, que no son herramientas para modelos de imagen de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| SLO-CFP-GAN-Translation | CycleGAN | Traducción SLO ↔ CFP | no disponible | Repo Hugging Face (~0,1 GB) |
| Otros CycleGAN de dominio retiniano | CycleGAN | Traducción entre modalidades | no disponible | no disponible en la información proporcionada |
| Modelos de segmentación de fondo de ojo | CNN/U-Net | Segmentación de disco y copa | no disponible | no disponible en la información proporcionada |

No se dispone de información suficiente para una comparativa detallada con alternativas concretas de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si su uso comercial está permitido; conviene contactar con los autores antes de integrarlo en un producto.
- No hay métricas publicadas de fidelidad clínica de las imágenes generadas; existe riesgo de artefactos que alteren estructuras relevantes (vasos, disco óptico, copa).
- La model card solo declara el idioma `en` en metadatos; no hay descripción multilingüe ni de documentación adicional.
- No se documenta el dominio ni las poblaciones con las que se entrenó: posibles sesgos por subrepresentación étnica, de edad o de patología.
- El modelo no es un clasificador de glaucoma; usarlo como herramienta de diagnóstico requiere validación clínica prospectiva.
- Dependencia de PyTorch y de una arquitectura de generadores no documentada: sin el código de definición de red, los pesos pueden ser difíciles de cargar correctamente.
- Repositorio con 0 descargas y 0 likes; sin evidencia de uso en producción ni mantenimiento activo.

## Enlaces

- Hugging Face: https://huggingface.co/harvardairobotics/SLO-CFP-GAN-Translation
- Artículo asociado: Majid, Iyad; Zebardast, Nazlee; Wang, Mengyu. *Generative Artificial Intelligence for Retinal Image Translation to Improve Glaucoma Screening With Deep Learning*. Translational Vision Science & Technology, 14(11), 36, 2025.
