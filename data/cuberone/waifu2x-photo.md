# cuberone/Waifu2x-Photo

## Resumen

Waifu2x-Photo es un modelo de superresolución de imágenes y eliminación de ruido basado en la arquitectura upconv_7 de waifu2x (Photo Denoise 2, 2x) de nagadomi, convertido a Core ML por el usuario cuberone. El modelo está pensado para ampliar imágenes de 142 × 142 píxeles a 256 × 256 píxeles aplicando denoising simultáneamente, y se distribuye como un paquete `.mlpackage` de Core ML destinado a la aplicación "Dabbed".

El repositorio contiene únicamente el paquete Core ML (los tres archivos del paquete suman 2.222.637 bytes) y el modelo no incluye pesos en safetensors ni GGUF, solo el formato Core ML. No hay información sobre entrenamiento, dataset, benchmarks ni evaluación publicada. Su interés es acotado: es una reimplementación aislada de una red conocida de superresolución para un caso de uso concreto en Apple Silicon, sin métricas ni soporte documentado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional de superresolución upconv_7 (waifu2x Photo Denoise 2, 2x) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible (distribuido como paquete Core ML) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlpackage`); requiere compilación local |

## Arquitectura y entrenamiento

El modelo procede de la red `upconv_7/photo/noise2_scale2.0x_model.json` de waifu2x de nagadomi, una arquitectura de superresolución con bloques de upconv y una rama de denoising (Photo Denoise 2). cuberone ha convertido esa red a Core ML, pero no documenta cambios en la arquitectura, dataset de entrenamiento, número de tokens ni proceso de ajuste.

Los únicos datos técnicos del funcionamiento recogidos en la model card son operativos: el modelo procesa tiles RGB normalizados de 142 × 142 píxeles y devuelve 256 × 256 píxeles, requiere 7 píxeles de contexto a cada lado del tile y el canal alfa debe tratarse por separado. No se indica ninguna innovación adicional ni resultados de entrenamiento.

## Capacidades

- Superresolución de imágenes con factor 2x: entrada 142 × 142 → salida 256 × 256 píxeles por tile.
- Denoising integrado (Photo Denoise 2) aplicado concurrentemente a la ampliación.
- Procesamiento por tiles RGB normalizados con solapamiento de contexto de 7 píxeles por lado.
- Ejecución local en Core ML; el paquete debe compilarse antes de su uso.
- Tratamiento del canal alfa no incluido, debe gestionarse externamente.
- No soporta generación de texto, tool calling, agentes ni capacidades de lenguaje.

## Casos de uso

- Ampliación de fotografías en aplicaciones de escritorio o móviles de Apple: al estar en Core ML, la inferencia se integra en pipelines de macOS/iOS con el runtime de Apple y resulta adecuada para maquetación o impresión de imágenes de baja resolución.
- Restauración de fondos y texturas en la aplicación Dabbed: el modelo se diseñó para ese contexto y su tamaño compacto (2,2 MB) permite incluirlo sin inflar el binario.
- Limpieza de ruido en capturas escaneadas a resolución reducida: el denoising de Photo Denoise 2 reduce el grano antes de la ampliación 2x.
- Mejora de miniaturas y avatares antes de mostrarlos en retina: la salida 256 × 256 se ajusta a tamaños de UI de alta densidad.
- Preprocesado de imágenes para modelos de visión posteriores: ampliar y limpiar un dataset de entrada en local evita subir las imágenes a servidores de terceros.
- Prototipado de pipelines on-device con privacidad: la inferencia completamente local apta para escenarios donde las imágenes no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye PSNR, SSIM ni comparaciones con la red original ni con otras soluciones de superresolución.

## Requisitos de hardware

- Inferencia únicamente en Core ML, por lo que requiere hardware Apple (Apple Silicon o Neural Engine; no está documentado si el paquete funciona en Macs Intel).
- VRAM/acelerador: no disponible; el consumo exacto no se publica.
- No cabe plantearse despliegue en GPU NVIDIA o AMD con el paquete dado (Core ML).
- Opciones de despliegue: compilar el `.mlpackage` localmente y ejecutarlo con el runtime Core ML; no se documentan alternativas (llama.cpp, vLLM, Ollama, TGI no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Tamaño / formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Waifu2x-Photo (cuberone) | Superresolución 2x + denoise | 2,2 MB, Core ML | MIT | Hugging Face, compilación local |
| waifu2x Photo Denoise 2 (nagadomi) | Superresolución 2x + denoise | JSON original; binarios del proyecto | MIT (proyecto waifu2x) | GitHub |
| Real-ESRGAN | Superresolución | Pesos en PyTorch | BSD-3-Clause (según proyecto) | GitHub / Hugging Face |

No hay datos de rendimiento del modelo convertido que permitan una comparación numérica con Real-ESRGAN u otras opciones; la única ventaja verificable de Waifu2x-Photo es su formato Core ML y su tamaño muy reducido.

## Limitaciones y advertencias

- No existen métricas verificadas: ni PSNR, ni SSIM, ni evaluación cualitativa publicada; no hay garantía de que la conversión a Core ML conserve la calidad de la red original.
- El paquete requiere compilación local antes de su uso; no es un modelo listo para cargar directamente.
- El denoising puede suavizar detalles pequeños, tal como advierte la propia model card.
- El canal alfa no se procesa: las imágenes con transparencia deben tratarse por separado o perderán la transparencia.
- Repositorio con 0 descargas y 0 likes: sin uso comunitario validado ni issues resueltas que sirvan de referencia.
- No se documenta el dataset de entrenamiento original ni el proceso de conversión más allá de la referencia al commit de nagadomi.
- Licencia MIT, permitida para uso comercial, sin restricciones adicionales conocidas.
- No aplica fuera del ecosistema Apple.

## Enlaces

- Hugging Face: https://huggingface.co/cuberone/Waifu2x-Photo
- Repositorio waifu2x (red original): https://github.com/nagadomi/waifu2x
- Modelo original Photo Denoise 2, 2x: https://github.com/nagadomi/waifu2x/blob/3b728643ec382242815dc3f60cc1f3e772aee688/models/upconv_7/photo/noise2_scale2.0x_model.json
- NOTICE y LICENSE del repositorio: https://huggingface.co/cuberone/Waifu2x-Photo/blob/main/NOTICE y https://huggingface.co/cuberone/Waifu2x-Photo/blob/main/LICENSE
