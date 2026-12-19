# gavinlaw/gui-rl-opd-mg-image

## Resumen

`gavinlaw/gui-rl-opd-mg-image` no es un modelo de lenguaje, sino una imagen de contenedor Docker publicada en Hugging Face como archivo `image.tar` (27,0 GB) para entrenar y evaluar el proyecto gui-rl-opd. La imagen parte de `vllm/vllm-openai:v0.17.0` y añade MobileGym (commit `5fbd3f34be0e9780ae4b1e9d5089963ddbd05d38`, licencia Apache-2.0) compilado, junto con su dataset `data-v0.1.0` en `dist/cdn` bajo `/opt/mg`.

Incluye Node 22.21.1 y `uv` en `/opt/mg-tools`, Chromium de Playwright en `/opt/ms-playwright`, y el stack de entrenamiento de MobileGym (verl 0.7.1 vendorizado, rLLM, model gateway y flash-attn 2.8.1) sobre un entorno Python con torch 2.10.0+cu129, vLLM 0.17.0 y transformers 4.57.6. Su relevancia es de reproducibilidad: encapsula un entorno completo de RL para agentes GUI móviles, evitando conflictos de dependencias entre versiones de CUDA, vLLM y Playwright.

El repositorio no contiene pesos de modelo, tokenizador ni pipeline de inferencia; su propósito es servir de base de ejecución para entrenamiento y evaluación, no de inferencia directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; imagen Docker basada en `vllm/vllm-openai:v0.17.0`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (componentes con licencias propias: vLLM y MobileGym Apache-2.0, Chromium BSD, librerias CUDA bajo terminos de NVIDIA) |
| Formato de pesos | no disponible (artefacto: `image.tar`, archivo Docker de 27.027.361.792 bytes, sha256 `f04e8c8f701257c8ba7872561edb9233b66793f77a8f88672c672927a4b18747`) |

Datos adicionales del artefacto: se carga como `localhost/sglang-omni-jaxan/gui-rl-opd/mg-image:1c0722509efb` (image id `32d21652f2ab`); el tag `1c0722509efb` es el hash de los dos scripts de setup que construyen la imagen.

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el artefacto es un entorno de ejecución, no un modelo entrenado. La imagen empaqueta el stack de entrenamiento por refuerzo de MobileGym, que incluye verl 0.7.1 vendorizado, rLLM, un model gateway y flash-attn 2.8.1, sobre torch 2.10.0+cu129, vLLM 0.17.0 y transformers 4.57.6.

El componente MobileGym se compila desde el commit `5fbd3f34be0e9780ae4b1e9d5089963ddbd05d38` y se instala en `/opt/mg`, junto con el dataset `data-v0.1.0` en `dist/cdn`. El entorno de agentes GUI se apoya en Node 22.21.1, `uv` y Chromium de Playwright para la interacción con interfaces web/móviles simuladas. No se proporcionan datos sobre el modelo base que entrena gui-rl-opd, número de tokens, composición del dataset ni si se emplea RLHF o DPO.

## Capacidades

- Entrenamiento por refuerzo de agentes GUI mediante el stack verl/rLLM incluido en la imagen.
- Evaluación de agentes en entornos MobileGym con Chromium y Playwright para interacción con páginas.
- Servidor de inferencia compatible con la API OpenAI vía vLLM 0.17.0 (el base image `vllm/vllm-openai:v0.17.0`).
- Model gateway para enrutar peticiones entre componentes del stack de entrenamiento.
- Atención acelerada con flash-attn 2.8.1 sobre CUDA (torch 2.10.0+cu129).
- Dataset `data-v0.1.0` servido localmente desde `dist/cdn` para tareas de entrenamiento/evaluación.
- No se documentan capacidades de generación de texto, visión, tool calling, agentes multi-paso ni multilingüismo propias del artefacto, al no contener pesos.

## Casos de uso

- Reproducción de experimentos de RL para agentes GUI: cargar la imagen con `docker load -i image.tar` y ejecutar el pipeline de verl/rLLM contra MobileGym para replicar los resultados de gui-rl-opd sin resolver manualmente las dependencias.
- Evaluación de políticas de agentes móviles: usar Chromium de Playwright y el dataset `data-v0.1.0` para medir tasas de éxito en tareas de interacción con interfaces, con el model gateway gestionando las llamadas al modelo.
- Servidor de inferencia en el mismo contenedor: aprovechar el base image `vllm/vllm-openai:v0.17.0` para levantar un endpoint compatible con OpenAI y servir el modelo que se esté entrenando o evaluando.
- Integración en pipelines de CI: el tag de imagen derivado del hash de los scripts de setup (`1c0722509efb`) permite fijar una versión reproducible del entorno de entrenamiento en flujos automatizados.
- Desarrollo de nuevos entornos MobileGym: extender el código en `/opt/mg` y recompilar contra el dataset en `dist/cdn` sin tocar el resto del stack (torch, vLLM, flash-attn).
- Despliegue en clúster con GPU: usar la imagen como base para jobs de entrenamiento con acceso a CUDA, ya que incluye torch 2.10.0+cu129 y flash-attn 2.8.1 preinstalados.
- Auditoría de licencias: al separar explícitamente las licencias de vLLM, MobileGym, Chromium y las librerías CUDA, la imagen facilita revisar el cumplimiento en entornos corporativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 27,0 GB para `image.tar` más el espacio de la imagen desempaquetada (tamaño expandido no disponible).
- VRAM: no disponible; depende del modelo que se sirva con vLLM 0.17.0 o se entrene con verl/rLLM, no del artefacto en sí.
- GPU: la imagen incluye torch 2.10.0+cu129 y flash-attn 2.8.1, por lo que requiere GPU NVIDIA compatible con CUDA 12.9 para las rutas aceleradas; modelos concretos recomendados (A100, H100, RTX 4090) no disponibles.
- Consumer GPU: no disponible; la viabilidad depende del modelo cargado y de la cuantización empleada, no documentada.
- Despliegue: Docker (`docker load -i image.tar`), con vLLM 0.17.0 como servidor de inferencia compatible con OpenAI y Playwright/Chromium para los entornos GUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto es una imagen de contenedor de entrenamiento/evaluación, no un modelo, por lo que no hay comparación directa con modelos de lenguaje. Como referencia de categoría, podría compararse con otras imágenes de entornos de RL para agentes (por ejemplo, imágenes oficiales de verl o rLLM), pero no se dispone de datos de esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni pipeline de inferencia; no puede usarse directamente para generar texto.
- El tamaño de 27,0 GB y la dependencia de CUDA 12.9 limitan su despliegue en máquinas sin GPU NVIDIA o con poco espacio en disco.
- Licencias heterogéneas: aunque el repositorio declara Apache-2.0, los componentes internos tienen licencias propias (Chromium BSD, librerías CUDA bajo términos de NVIDIA); es necesario revisar cada una para uso comercial.
- El tag de imagen (`1c0722509efb`) depende del hash de los scripts de setup; cualquier cambio en esos scripts invalida la reproducibilidad del tag.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje.
- La imagen fija versiones concretas (vLLM 0.17.0, torch 2.10.0+cu129, transformers 4.57.6, verl 0.7.1); actualizar cualquiera de ellas puede romper la compatibilidad con MobileGym y flash-attn.
- No hay información sobre el modelo base que entrena gui-rl-opd, por lo que no se pueden evaluar sus capacidades ni su rendimiento a partir de este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/gavinlaw/gui-rl-opd-mg-image
- MobileGym (GitHub): https://github.com/Purewhiter/mobilegym
