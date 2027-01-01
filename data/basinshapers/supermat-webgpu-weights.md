# BasinShapers/supermat-webgpu-weights

## Resumen

SuperMat WebGPU Weights es un paquete de pesos derivado del modelo SuperMat, desarrollado originalmente por Yijia Hong y colaboradores y adaptado por BasinShapers para ejecutarse en el navegador mediante el Kaminos WebGPU Inference Kit. Resuelve un problema concreto de gráficos por computador: la descomposición de materiales a partir de una única fotografía, generando mapas de albedo, rugosidad y metalicidad compatibles con flujos de trabajo PBR (physically based rendering).

El paquete no contiene código ejecutable: incluye únicamente los pesos convertidos de float32 a binary16, empaquetados en fragmentos de 16 MiB con hashes SHA-256 para su verificación. La arquitectura subyacente es la del modelo SuperMat original, construido sobre Stable Diffusion 2.1 como componente VAE y orientado a tareas de image-to-image. El repositorio ocupa 3,9 GB e incorpora 13 recursos descritos en un manifiesto `f16/package.json`.

Su relevancia ahora radica en que habilita inferencia local en GPU del navegador vía WebGPU sin servidor, lo que permite aplicar descomposición de materiales y reiluminación interactiva directamente en herramientas web de diseño 3D. La licencia es CreativeML Open RAIL++-M (heredada de Stable Diffusion 2.1), con las restricciones de uso de la Sección III y del Anexo A.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de SuperMat (image-to-image) con VAE de Stable Diffusion 2.1; no se detalla la arquitectura interna |
| Parametros totales | no disponible (el paquete descarga 1.939.155.200 bytes de pesos) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | binary16 (f16) para matrices y convoluciones; float32 para vectores y condicionamiento |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | Paquete Kaminos con manifiesto JSON, tensores empaquetados en fragmentos de 16 MiB y copias de bundle completo; hashes SHA-256 |

## Arquitectura y entrenamiento

El modelo base SuperMat se orienta a la descomposición de materiales de una sola imagen: a partir de una fotografía produce mapas de albedo, rugosidad y metalicidad. El paquete de BasinShapers no introduce entrenamiento adicional ni parámetros nuevos; según la model card, la única modificación consiste en convertir pesos de matriz y convolución de float32 a binary16, mantener vectores y condicionamiento en float32 y empaquetar los tensores para su carga en GPUs de navegador. El checkpoint fuente es `supermat.pth` procedente de `oyiya/SuperMat`, y el VAE proviene de `sd2-community/stable-diffusion-2-1`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta una innovación técnica específica más allá del empaquetado chunked con verificación SHA-256 y la conversión a media precisión para WebGPU.

## Capacidades

- Descomposición de materiales PBR a partir de una única imagen: albedo, rugosidad y metalicidad.
- Generación de mapas para reiluminación interactiva combinada con geometría MoGe en la demo Material Photograph.
- Inferencia en el navegador mediante WebGPU a través del Kaminos Inference Kit.
- Carga de pesos por fragmentos de 16 MiB con verificación individual y posibilidad de subida parcial.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Herramientas web de diseño 3D: cargar los pesos en el navegador vía WebGPU permite obtener mapas de albedo, rugosidad y metalicidad de una fotografía sin enviar datos a un servidor, útil para editores de materiales en línea.
- Reiluminación interactiva: combinando los mapas SuperMat con geometría MoGe (como en la demo Material Photograph) se puede previsualizar cómo cambia un objeto bajo distintas condiciones de luz.
- Prototipado de assets para videojuegos: generar mapas PBR rápidos a partir de fotografías de referencia antes de pasar a herramientas de autoría como Substance.
- Demos educativas de gráficos por computador: mostrar en el navegador cómo se descompone una imagen en canales físicos sin infraestructura de servidor.
- Pipelines de captura móvil: procesar fotos tomadas con el móvil en el propio dispositivo para obtener mapas aproximados de material.
- Integración en visores WebGPU personalizados: usar el adaptador de Kaminos con una URL de commit inmutable del Hub para cargar los pesos por fragmentos y validar integridad con SHA-256.
- Validación de despliegue edge: probar la carga chunked y el consumo de memoria WebGPU en distintos perfiles de dispositivo antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete descarga 1.939.155.200 bytes de pesos en binary16, lo que supone una cota inferior aproximada de 1,9 GB solo para pesos, más activaciones y el VAE en float32/float16.
- GPU recomendadas: no se especifican modelos concretos; requiere un navegador y GPU compatibles con WebGPU.
- Compatibilidad con GPU de consumo: no confirmada en la información; por el tamaño de pesos (≈1,9 GB) podría ser viable en GPUs de consumo con WebGPU, pero no se documenta.
- Opciones de despliegue: Kaminos WebGPU Inference Kit (adaptador `createSuperMatAdapter`), rutas de carga `chunks` o `bundle`, con URL de commit inmutable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BasinShapers/supermat-webgpu-weights | no disponible | no disponible | no disponible | CreativeML Open RAIL++-M | Hugging Face, pesos empaquetados para WebGPU |
| oyiya/SuperMat | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (checkpoint fuente) |
| sd2-community/stable-diffusion-2-1 | no disponible | no disponible | no disponible | CreativeML Open RAIL++-M | Hugging Face (proveedor del VAE) |

No se dispone de datos de benchmarks ni de parámetros comparables para establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no documentado; al tratarse de descomposición de imágenes, los errores se manifestarían como mapas de material incorrectos.
- Limitaciones de contexto o idioma: no hay datos de idiomas; el modelo opera sobre imágenes.
- Restricciones de licencia: el uso y la redistribución están sujetos a la licencia CreativeML Open RAIL++-M, incluidas la Sección III y el Anexo A; el aviso MIT del proyecto SuperMat original no elimina esas restricciones.
- Restricciones de uso comercial: las restricciones RAIL++-M pueden limitar ciertos usos; conviene revisar el Anexo A antes de desplegarlo en producción.
- Caveat técnico: el repositorio contiene solo pesos, no código ejecutable; es necesario el adaptador de Kaminos para cargarlos.
- Se recomienda usar un commit inmutable del Hub en la URL de pesos para garantizar la integridad de la carga.
- La conversión a binary16 puede introducir pérdida de precisión respecto al checkpoint original en float32, aunque vectores y condicionamiento se mantienen en float32.

## Enlaces

- Hugging Face: https://huggingface.co/BasinShapers/supermat-webgpu-weights
- Kaminos WebGPU Inference Kit: https://github.com/lyonsno/kaminos/tree/main/webgpu-inference-kit
- Adaptador Kaminos models/supermat: https://github.com/lyonsno/kaminos/tree/main/models/supermat
- Demo Material Photograph: https://lyonsno.github.io/kaminos/inference-kit/material-photo/
- Checkpoint SuperMat (oyiya): https://huggingface.co/oyiya/SuperMat/tree/91ffb8edaf259a1e5bbcbcd53b702ad44d70b709
- VAE Stable Diffusion 2.1 (sd2-community): https://huggingface.co/sd2-community/stable-diffusion-2-1/tree/bb2154823665391b4fb29b0b9cf82a198964ee05
- Proyecto SuperMat original: https://github.com/hyj542682306/SuperMat
