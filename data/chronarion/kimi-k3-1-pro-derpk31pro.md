# chronarion/Kimi-K3.1-Pro-derpk31pro

## Resumen

Kimi K3.1 Pro derpk31pro es un repositorio de pesos derivados del modelo Moonshot AI Kimi-K3.1-Pro, empaquetados por el autor chronarion para su uso exclusivo con los motores de inferencia derpk31pro (1.8 o superior) y derpk31duo. No se trata de un modelo reentrenado: los pesos de Moonshot se reorganizan y, en un caso concreto, se cuantizan previamente para reducir el espacio de almacenamiento y facilitar el despliegue en una única estación DGX Station GB300, evitando el checkpoint original de 1,56 TB.

El paquete, de 1596,5 GB en total, se divide en tres directorios: `store/` (1,47 TB) con los 82.432 expertos del modelo empaquetados como dos mitades de 2 bits por peso; `stripped/` (115 GB) con todo lo demás (tokenizer, configuración y pesos no expertos); y `inproj/` (13 GB) con las proyecciones de entrada de las 69 capas de atención lineal cuantizadas a 4 bits mediante GPTQ. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) que combina atención lineal y atención estándar, aunque los detalles finos del modelo base no están disponibles en la ficha.

Su relevancia es operativa: permite servir Kimi K3.1 Pro con el motor propio del autor en hardware concreto (DGX Station GB300) sin cargar el checkpoint completo de Moonshot. El repositorio no incluye información de benchmarks ni del proceso de entrenamiento, y la licencia del modelo base (Kimi K3.1-Pro License) se redistribuye como `LICENSE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 69 capas de atención lineal según el empaquetado del autor. Detalles completos del modelo base no disponibles |
| Parametros totales | No disponible (el repo contiene 82.432 expertos; el modelo base no especifica el total en esta ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de expertos en 4 bits divididos en dos mitades de 2 bits; proyecciones de entrada de atención lineal en 4 bits (GPTQ); resto de pesos en formato de Moonshot sin cuantizar adicionalmente |
| Idiomas soportados | No disponible |
| Licencia | Kimi K3.1-Pro License (etiquetada como `other`; archivo `LICENSE` incluido) |
| Formato de pesos | Safetensors, organizado en `store/`, `stripped/` e `inproj/` |

## Arquitectura y entrenamiento

El modelo base es Kimi-K3.1-Pro de Moonshot AI, un transformer con mezcla de expertos. Según el empaquetado descrito por el autor, el modelo tiene 82.432 expertos y 69 capas de atención lineal, lo que indica una combinación de atención lineal y estándar. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se empleó RLHF o DPO.

Este repositorio no entrena ni ajusta los pesos: reorganiza el checkpoint original de Moonshot. `store/` contiene los 82.432 expertos, cada peso dividido en dos mitades de 2 bits en dos archivos por capa; el motor usa la primera mitad para los expertos que mantiene en memoria CPU o en la segunda GPU, y recompone ambas mitades bit a bit para los expertos en memoria GPU. `stripped/` agrupa el tokenizer, los archivos de configuración y todos los pesos no expertos. `inproj/` contiene las proyecciones de entrada de las 69 capas de atención lineal cuantizadas a 4 bits mediante GPTQ (arXiv:2210.17323), calibradas con estadísticas de las propias entradas de cada capa sobre texto de validación, para acercar las respuestas al modelo oficial sin coste adicional de velocidad. El repositorio no documenta innovaciones de entrenamiento propias.

## Capacidades

- Generación de texto en el pipeline `text-generation`, heredada del modelo base Kimi-K3.1-Pro.
- Razonamiento, código y matemáticas: capacidades del modelo base no verificadas en esta ficha (no hay benchmarks ni documentación de la model card del base en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Servicio de Kimi K3.1 Pro en una única DGX Station GB300: descargar el paquete con `hf download chronarion/Kimi-K3.1-Pro-derpk31pro --local-dir /models/k31-derpk31pro` y arrancar derpk31pro 1.8+ apuntando a ese directorio, evitando los 1,56 TB del checkpoint original.
- Despliegue distribuido en dos DGX Station GB300: usar derpk31duo 1.7+ sobre los mismos archivos para repartir la carga entre dos nodos, con los expertos de la segunda GPU servidos desde `store/`.
- Verificación de integridad en producción: ejecutar `sha256sum -c MANIFEST.sha256` tras la descarga (lee todos los archivos) para asegurar que el paquete está completo antes de arrancar el servidor.
- Evaluación de calidad de cuantización: comparar respuestas del modelo con `inproj/` presente frente a su ausencia, aprovechando que las proyecciones están calibradas con GPTQ sobre las propias entradas de cada capa.
- Reproducción de entornos de investigación con presupuesto de almacenamiento limitado: el empaquetado en tres directorios permite servir el modelo sin el checkpoint completo de Moonshot.
- Integración en pipelines de texto generado: siempre que el motor derpk31pro/derpk31duo lo soporte, el paquete se expone como endpoint de generación de texto; para cualquier otro motor debe usarse `moonshotai/Kimi-K3.1-Pro`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; está pensado para servirse en una estación DGX Station GB300 (modelo de hardware objetivo del autor).
- GPU recomendadas: DGX Station GB300 para derpk31pro; dos DGX Station GB300 para derpk31duo. Otras GPU no están contempladas en la documentación del repositorio.
- Cabe en GPU de consumo: no hay información que lo indique; el tamaño del repo (1596,5 GB) y el requisito de GPU de estación DGX GB300 lo descartan.
- Opciones de despliegue: únicamente derpk31pro 1.8+ y derpk31duo (1.7+ usa `inproj/`; versiones anteriores lo ignoran). Para cualquier otro motor hay que usar `moonshotai/Kimi-K3.1-Pro`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chronarion/Kimi-K3.1-Pro-derpk31pro | No disponible (82.432 expertos) | No disponible | Kimi K3.1-Pro License | Hugging Face; motor derpk31pro/derpk31duo |
| moonshotai/Kimi-K3.1-Pro (base) | No disponible | No disponible | Kimi K3.1-Pro License | Hugging Face; cualquier motor compatible |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con derpk31pro 1.8+ o derpk31duo; para otros motores hay que usar el modelo base `moonshotai/Kimi-K3.1-Pro`.
- Hipótesis de cuantización: `inproj/` aplica GPTQ a las proyecciones de entrada de las 69 capas de atención lineal, lo que puede introducir pequeñas desviaciones respecto al modelo oficial; `store/` mantiene los pesos en bit a bit sin redondeo adicional.
- No es un modelo reentrenado ni afinado: cualquier comportamiento del modelo base (sesgos, alucinaciones) se hereda.
- Ausencia de datos verificables: no hay benchmarks, idiomas soportados, longitud de contexto ni número de parámetros activos documentados en la información disponible.
- Licencia: Kimi K3.1-Pro License; el uso comercial debe revisarse en el archivo `LICENSE` incluido, no en la ficha.
- Infraestructura: el despliegue exige DGX Station GB300; no hay información de soporte en GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/chronarion/Kimi-K3.1-Pro-derpk31pro
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio derpk31pro: https://github.com/chronarion/derpk31pro (Getting started: https://github.com/chronarion/derpk31pro#getting-started)
- Repositorio derpk31duo: https://github.com/chronarion/derpk31duo
- Paper GPTQ: https://arxiv.org/abs/2210.17323
