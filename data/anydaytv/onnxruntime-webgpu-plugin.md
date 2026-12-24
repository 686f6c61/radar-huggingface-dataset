# anydaytv/onnxruntime-webgpu-plugin

## Resumen

`anydaytv/onnxruntime-webgpu-plugin` no es un modelo de lenguaje en sentido estricto, sino un plugin del execution provider WebGPU de ONNX Runtime 1.27, compilado a partir del código público de la etiqueta `plugin-ep-webgpu/v0.6.0` con una serie de parches aplicados y sin telemetría. Lo distribuye el usuario de Hugging Face `anydaytv` bajo licencia MIT y empaqueta dos archivos binarios (`tar.xz`) para Windows x86_64 y macOS arm64/x86_64, pensados para ejecutar modelos ONNX en la GPU de cualquier fabricante a través de Vulkan en Windows y Metal en macOS.

El interés de esta publicación radica en que elimina los informes de uso que incorpora el build oficial de Microsoft, algo relevante para entornos con requisitos de privacidad, despliegues aire-gap o auditorías de cumplimiento. No es una versión oficial de Microsoft. El repositorio de Hugging Face tiene 0.0 GB y no contiene pesos de modelo ni datos de entrenamiento: solo el plugin compilado y el archivo de avisos de licencias (`WEBGPU_PLUGIN_NOTICES.txt`).

El autor reporta una medición preliminar en Windows sobre una NVIDIA RTX 3080 Ti: 256 tokens generados con un modelo de 4B en cuantización int4 a 59 tokens por segundo, coherente con el execution provider CUDA. La build de macOS se ha compilado pero no se ha ejecutado en un Mac, según la propia model card.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (plugin de execution provider para ONNX Runtime 1.27; no es un modelo) |
| Parámetros totales | No disponible (no es un modelo de pesos) |
| Parámetros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (depende del modelo ONNX que se ejecute) |
| Tipos de cuantizacion | No disponible (el plugin es agnóstico; la model card cita una prueba con modelo de 4B en int4) |
| Idiomas soportados | No disponibles (depende del modelo ONNX cargado) |
| Licencia | MIT |
| Formato de pesos | No aplica; distribución en `.tar.xz` con biblioteca binaria y `WEBGPU_PLUGIN_NOTICES.txt` |

## Arquitectura y entrenamiento

No es un modelo entrenado, por lo que no hay arquitectura de red, dataset ni proceso de entrenamiento que describir. Se trata de un módulo de ejecución para ONNX Runtime 1.27 correspondiente a la etiqueta `plugin-ep-webgpu/v0.6.0`, recompilado desde el código fuente público con los parches incluidos en `patches/`. El plugin habilita el execution provider WebGPU, que permite delegar la inferencia en la GPU mediante Vulkan en Windows y Metal en macOS, cubriendo tarjetas de cualquier fabricante (NVIDIA, AMD, Intel, Apple).

Los dos únicos cambios técnicos declarados son la eliminación de telemetría y la aplicación de esos parches sobre la fuente oficial. Los artefactos publicados son `onnxruntime-webgpu-0.6.0-windows.tar.xz` (Windows x86_64, SHA-256 `4b44e81de94f88d70424f8a37be4ae023b745794ba02c87b6d6072759d2abd42`) y `onnxruntime-webgpu-0.6.0-macos.tar.xz` (macOS arm64 y x86_64 combinados, SHA-256 `8df0a160aba02ae2f80418e52b56610d7ef73a0a924406546b5a0eb860c1b10e`).

## Capacidades

- Ejecución de modelos en formato ONNX sobre el execution provider WebGPU de ONNX Runtime 1.27.
- Aceleración por GPU independiente del fabricante: Vulkan en Windows y Metal en macOS.
- Compatibilidad con cuantizaciones reducidas, incluida int4 (el autor reporta una prueba con un modelo de 4B en int4).
- Distribución sin telemetría: no emite informes de uso a servidores remotos.
- Inclusión de `WEBGPU_PLUGIN_NOTICES.txt` con las licencias de todas las dependencias enlazadas.
- Verificación de integridad mediante SHA-256 publicado para cada archivo.
- No incluye capacidades de generación, razonamiento, visión, tool calling ni agentes por sí mismo: todas dependen del modelo ONNX que se cargue.

## Casos de uso

- Inferencia local en escritorios Windows con GPU AMD o Intel: instalar el plugin y apuntar ONNX Runtime a él permite ejecutar modelos ONNX en tarjetas sin CUDA, usando Vulkan como backend.
- Despliegue en macOS sobre Apple Silicon: la build única arm64/x86_64 permite usar Metal sin recompilar, útil para aplicaciones de escritorio que ya consumen ONNX Runtime.
- Entornos con requisitos estrictos de privacidad o air-gapped: al no incluir telemetría, el binario es adecuado cuando no se permite que una biblioteca de inferencia envíe informes de uso.
- Integración en aplicaciones de escritorio multiplataforma: distribuir el plugin empaquetado en un instalador evita que el usuario tenga que compilar ONNX Runtime desde fuente para habilitar WebGPU.
- Prototipado de modelos cuantizados a int4: el caso reportado con un modelo de 4B a 59 tokens/s indica un rendimiento viable para demos interactivas en una RTX 3080 Ti.
- Auditorías de cumplimiento y cadena de suministro: el SHA-256 publicado y el archivo de avisos de licencias facilitan la verificación de binarios en flujos de revisión.
- Pipelines de CI que reproduzcan un entorno de inferencia determinista: fijar el binario por hash y versión (`plugin-ep-webgpu/v0.6.0`) reduce variabilidad entre máquinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo ofrecido por el autor es una medición de throughput en Windows con una NVIDIA RTX 3080 Ti: 256 tokens generados con un modelo de 4B en int4 a 59 tokens por segundo, con resultado idéntico al del execution provider CUDA en la misma prueba.

## Requisitos de hardware

- GPU compatible con Vulkan en Windows o con Metal en macOS; el plugin cubre tarjetas de cualquier fabricante (NVIDIA, AMD, Intel, Apple).
- Medición reportada: RTX 3080 Ti con un modelo de 4B en cuantización int4 alcanza 59 tokens por segundo, con los mismos 256 tokens de salida que el execution provider CUDA.
- La build de macOS (arm64 y x86_64) ha sido compilada pero no ejecutada en un Mac según la model card; el rendimiento esperado en Apple Silicon no está verificado.
- VRAM requerida: no disponible; depende del modelo ONNX y de su cuantización.
- Opciones de despliegue: el plugin se utiliza con ONNX Runtime 1.27 en Windows o macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo el dato de 59 tokens/s citado en RTX 3080 Ti con modelo de 4B int4.

## Comparativa con modelos similares

| Aspecto | anydaytv/onnxruntime-webgpu-plugin | ONNX Runtime oficial (Microsoft) | Alternativas de runtime |
|---|---|---|---|
| Tipo | Plugin EP WebGPU recompilado | Builds oficiales de ONNX Runtime | DirectML (Windows), MPS/Metal, Vulkan directo |
| Telemetría | Eliminada | Incluida en algunos builds | Variable |
| Plataformas | Windows x86_64 y macOS arm64/x86_64 | Amplia cobertura oficial | Depende del backend |
| Licencia | MIT | MIT (Copyright Microsoft) | Variable |
| Mantenimiento | Publicación individual del autor | Mantenimiento corporativo continuo | Depende del proyecto |
| Verificación | SHA-256 publicado | Firma y releases oficiales | Variable |

No se dispone de datos comparativos de rendimiento frente a los builds oficiales ni frente a otros backends más allá de la referencia al execution provider CUDA en RTX 3080 Ti.

## Limitaciones y advertencias

- No es una versión oficial de Microsoft; la model card lo declara explícitamente.
- La build de macOS está compilada pero no probada en ejecución sobre un Mac, por lo que su funcionamiento no está verificado.
- No hay datos de rendimiento más allá de una única prueba en Windows con RTX 3080 Ti y un modelo de 4B int4.
- El repositorio no contiene pesos ni modelos de referencia; el usuario debe aportar su propio modelo ONNX.
- Al aplicar parches sobre `plugin-ep-webgpu/v0.6.0`, la build puede divergir del comportamiento del upstream y no recibirá correcciones automáticas.
- No hay datos sobre cobertura de operadores, compatibilidad de versiones de ONNX, ni sobre si el plugin funciona con todas las variantes de modelos cuantizados.
- Al proceder de un autor individual y con 0 descargas y 0 likes en el momento de la consulta, no ha sido validado por la comunidad.
- La licencia MIT permite uso comercial, pero las licencias de las dependencias enlazadas deben revisarse en `WEBGPU_PLUGIN_NOTICES.txt`, no incluidas en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/anydaytv/onnxruntime-webgpu-plugin
- Repositorio oficial de ONNX Runtime: https://github.com/microsoft/onnxruntime (referenciado en la model card; no se encontraron otros enlaces en la búsqueda web)
- Ficha del autor: https://huggingface.co/anydaytv
