# ansango/kit

## Resumen

`ansango/kit` es un repositorio de artefactos de traducción neuronal que agrupa modelos de Firefox Translations (uno por par de idiomas) junto con el motor Bergamot y las builds de ONNX Runtime Web (WASM y WebGPU). Lo mantiene el autor `ansango` como dependencia de los paquetes `@ansango/kit`, que descargan estos ficheros bajo demanda y los almacenan en el dispositivo del usuario para ejecutar la traducción en el navegador o en una WebView, sin conexión a internet.

El repositorio no contiene pesos propios ni un modelo entrenado por `ansango`: cada fichero es una copia sin modificar de su fuente original. El componente de traducción (carpeta `firefox-translations`) procede de `mozilla/translations`, bajo licencia MPL-2.0, y el motor de inferencia (carpeta `onnx-runtime/1.31.1`) corresponde a `onnxruntime-web` 1.31.1 de Microsoft, bajo licencia MIT.

Su relevancia actual es de tipo práctico: permite empaquetar una pila de traducción offline completa, ejecutable en cliente, sin servidores ni APIs externas, con tamaño total de repositorio de 3,2 GB. La arquitectura concreta de cada modelo de traducción (Mariano/transformer de Bergamot, cuantización de los ONNX, número de parámetros por par) no está detallada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de traducción de Firefox Translations / motor Bergamot; pesos en ONNX) |
| Parametros totales | No disponible (varía por par de idiomas; no se indica en la información disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se especifica en la información proporcionada) |
| Idiomas soportados | No disponibles (la model card indica modelos "one per language pair" en `firefox-translations`, sin listar los pares) |
| Licencia | Por carpeta (`per-folder`): `firefox-translations` bajo MPL-2.0; `onnx-runtime/1.31.1` bajo MIT |
| Formato de pesos | ONNX; runtimes ONNX Runtime Web en build WASM y WebGPU |

## Arquitectura y entrenamiento

El componente de traducción se apoya en el proyecto Mozilla Translations y en el motor Bergamot, empaquetado con ONNX Runtime Web (builds WASM y WebGPU de la versión 1.31.1). La inferencia se plantea en el cliente: los paquetes `@ansango/kit` descargan los ficheros bajo demanda y los conservan en el dispositivo, de modo que la traducción puede ejecutarse offline en navegador o WebView.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de ajuste (RLHF/DPO) ni innovaciones técnicas específicas de estos ficheros: son copias sin modificar de modelos y binarios ya publicados por Mozilla y Microsoft.

## Capacidades

- Traducción automática de texto por pares de idiomas (el repositorio incluye un modelo por par en la carpeta `firefox-translations`, pero no se detallan los pares disponibles).
- Ejecución 100 % en cliente mediante ONNX Runtime Web, con backends WASM y WebGPU.
- Funcionamiento offline: los ficheros se descargan bajo demanda y se almacenan en el dispositivo.
- Integración en aplicaciones web en navegador y en WebView.
- No se documentan capacidades de generación de texto abierta, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo "thinking": el pipeline declarado es exclusivamente `translation`.
- Uso multilingüe: limitado a los pares de idiomas concretos incluidos; la lista no está disponible.

## Casos de uso

- Traducción integrada en una web o extensión de navegador: cargar los modelos ONNX y el runtime WASM/WebGPU bajo demanda y traducir contenido directamente en el cliente, sin enviar texto a servidores externos.
- Aplicaciones web offline: traducción de interfaces o contenido en escenarios con conectividad intermitente, ya que los ficheros se conservan en el dispositivo tras la primera descarga.
- Aplicaciones híbridas con WebView (móvil o escritorio): embeber la pila de ONNX Runtime Web en una WebView para ofrecer traducción local con privacidad de datos.
- Procesado de documentos sensibles: la traducción se realiza en el dispositivo, lo que evita exfiltrar el contenido a un servicio en la nube (adecuado para uso interno o entornos regulados).
- Traducción de páginas técnicas o documentación en herramientas de desarrollo: el runtime WebGPU permite aprovechar la GPU local para reducir la latencia en volúmenes moderados de texto.
- Prototipado de funciones de traducción multilingüe sin infraestructura: el repositorio cubre tanto los modelos como los binarios del runtime, lo que simplifica el empaquetado de una demo o un producto piloto.
- Archivo y replicación reproducible: al ser copias literales de upstream (MPL-2.0 y MIT), sirve como espejo versionado de los artefactos usados por `@ansango/kit` (3,2 GB en total).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM de cliente: no disponible; no se indican requisitos de memoria ni tamaño por par de idiomas (el repositorio ocupa 3,2 GB en total, pero se descarga bajo demanda).
- GPU recomendadas: no disponible. El uso de WebGPU permite aceleración en el cliente, pero no se especifican modelos concretos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; depende de la disponibilidad de WebGPU en el navegador/WebView del usuario.
- Opciones de despliegue: ONNX Runtime Web con builds WASM y WebGPU, integrado en navegador o WebView mediante los paquetes `@ansango/kit`. No se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a pesos de traducción en ONNX para cliente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas / pares | Licencia | Despliegue |
|---|---|---|---|---|
| `ansango/kit` (`firefox-translations`) | Traducción ONNX (Bergamot) | Modelos por par, lista no disponible | Por carpeta: MPL-2.0 | Navegador/WebView (WASM, WebGPU) |
| Mozilla Translations (upstream) | Traducción ONNX (Bergamot) | Modelos por par | MPL-2.0 | Navegador, extensión Firefox |
| ONNX Runtime Web 1.31.1 (carpeta incluida) | Runtime, no modelo | No aplica | MIT | Navegador/WebView (WASM, WebGPU) |

No se dispone de datos de rendimiento ni de parámetros para comparar `ansango/kit` con otros modelos de traducción (por ejemplo, NLLB, M2M-100 o MarianMT) en la información proporcionada; la comparación se limita a la procedencia y a la licencia de sus componentes.

## Limitaciones y advertencias

- El repositorio no es un modelo único: cada carpeta tiene su propia licencia (`per-folder`), y el uso comercial debe revisarse carpeta por carpeta (MPL-2.0 para los modelos, MIT para el runtime).
- No se especifican los pares de idiomas incluidos ni la dirección de traducción de cada modelo; es imprescindible inspeccionar `firefox-translations` antes de integrarlo.
- No hay información sobre sesgos, calidad de traducción ni tasas de alucinación o errores por par de idiomas.
- El repositorio ocupa 3,2 GB; aunque el diseño es de descarga bajo demanda, la gestión de almacenamiento en cliente debe contemplarse en producción.
- Las capacidades reales dependen del soporte de WASM/WebGPU del navegador o WebView objetivo; el rendimiento con WebGPU no está cuantificado.
- El repositorio aparece con 0 descargas y 0 likes en Hugging Face; el mantenimiento y la actualización de los artefactos dependen del autor y de los proyectos upstream (Mozilla, Microsoft).
- La model card remite a `README.md` para la licencia; no hay un único texto de licencia aplicable a todo el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ansango/kit
- Paquetes `@ansango/kit`: https://github.com/ansango/kit
- Mozilla Translations (upstream de los modelos): https://github.com/mozilla/translations
- ONNX Runtime (upstream del runtime): https://github.com/microsoft/onnxruntime
- Paquete npm `onnxruntime-web` (versión 1.31.1): no disponible como enlace directo en la información proporcionada
- Licencia MPL-2.0 de `firefox-translations`: https://huggingface.co/ansango/kit/blob/main/firefox-translations/LICENSE
- Licencia MIT de ONNX Runtime Web: https://huggingface.co/ansango/kit/blob/main/onnx-runtime/1.31.1/LICENSE
- Avisos de terceros del runtime: https://huggingface.co/ansango/kit/blob/main/onnx-runtime/1.31.1/ThirdPartyNotices.txt
- Licencia general referenciada en la model card: https://huggingface.co/ansango/kit/blob/main/README.md
