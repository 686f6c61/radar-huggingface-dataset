# FluidInference/ace-step-webgpu-models

## Resumen

ACE-Step 1.5 Turbo — WebGPU model packages es un repositorio de distribución de pesos, no un modelo entrenado desde cero. Contiene los paquetes binarios del modelo de generación musical ACE-Step 1.5 Turbo (desarrollado por ACE-Step) reempaquetados para su ejecución en navegador mediante WebGPU. El repositorio lo publica FluidInference como espejo verificado por SHA-256 de los artefactos generados por el conversor determinista del runtime de su port web (`fluidaudio-web`, página `/music`), originalmente producidos por Hamza Qayyum (Narcotic Software).

El interés es práctico: permite ejecutar generación musical en el cliente sin backend, con pesos empaquetados en BF16/FP16 y direccionamiento por contenido. Los paquetes están divididos en tres bloques: referencia directa (codificadores, BF16 empaquetado, 58 ficheros, ~2,56 GB), DiT revisión 7 en FP16 denso (48 ficheros, ~3,02 GB) y VAE revisión 7 en FP16 (7 ficheros, ~0,17 GB), sumando 113 payloads y 3 manifiestos con 5.747.730.175 bytes (~10,5 GB de repo).

La relevancia actual es que demuestra un camino reproducible para llevar un modelo de difusión/transformer musical a WebGPU con verificación criptográfica de integridad, algo poco habitual en el ecosistema de modelos de audio. No obstante, la información disponible sobre arquitectura interna, entrenamiento y evaluación es mínima: la model card describe el empaquetado, no el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ACE-Step 1.5 Turbo; el repo contiene pesos DiT + VAE + codificadores) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (DiT rev. 7 y VAE rev. 7), BF16 empaquetado (paquete de referencia) |
| Idiomas soportados | no disponible (modelo de generación musical; la entrada textual depende del codificador del modelo base) |
| Licencia | MIT para el port y el empaquetado; los pesos conservan los términos upstream de ACE-Step y Qwen |
| Formato de pesos | payloads binarios direccionados por contenido con manifiestos y SHA-256 por fichero (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo subyacente. Por la composición de los paquetes se deduce una topología típica de generación musical por difusión: un backbone DiT (diffusion transformer) en FP16 denso como componente principal (~3,02 GB), un VAE en FP16 (~0,17 GB) para codificar/decodificar el espacio latente de audio, y un conjunto de codificadores de referencia en BF16 empaquetado (~2,56 GB) que incluyen el codificador de texto y material auxiliar. El manifiesto directo excluye explícitamente el material opcional de planner/semantic.

No hay información sobre volumen de datos de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de atención. Lo que sí está documentado es el pipeline de empaquetado: un conversor determinista (`model/convert.py --profile production`) produce prefijos inmutables direccionados por contenido, y el runtime autentica cada fichero contra el SHA-256 de su manifiesto antes de cargarlo. El sufijo "Turbo" del modelo base sugiere destilación o reducción de pasos de muestreo, pero no se aporta detalle técnico.

## Capacidades

- Generación de música y audio a partir de prompts, ejecutada íntegramente en el navegador mediante WebGPU.
- Codificación de condicionamiento textual mediante los codificadores incluidos en el paquete de referencia.
- Decodificación latente a audio mediante el VAE incluido.
- Carga verificada por integridad: cada payload se valida contra su SHA-256 antes de su uso.
- Ejecución sin backend: no requiere servidor de inferencia ni API remota.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y comportamiento agente: no disponible.
- Capacidades multilingues: no documentadas.
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Demo interactiva de generación musical en navegador: la página `/music` de `fluidaudio-web` carga estos paquetes y ejecuta el modelo en WebGPU, permitiendo al usuario probar prompts sin instalar nada ni enviar datos a un servidor.
- Prototipado de producto musical en cliente: equipos que quieran validar una función de generación de música dentro de una aplicación web pueden reutilizar el empaquetado y el runtime en lugar de construir un backend de inferencia.
- Herramientas creativas offline-first: al no depender de una API, el modelo puede integrarse en editores de audio web que funcionen tras la primera carga de los ~10,5 GB de pesos.
- Investigación sobre inferencia WebGPU: el repo sirve como referencia de empaquetado direccionado por contenido con verificación SHA-256, útil para estudiar técnicas de carga incremental y caché en el navegador.
- Evaluación comparativa de ports: al ser un espejo byte-exacto del tuple de producción, permite reproducir resultados del demo original (`acestep.narcotic.sh`) en entornos controlados.
- Distribución de pesos para entornos con requisitos de integridad: el esquema de manifiestos facilita auditar qué bytes exactos se ejecutan, útil en contextos de cumplimiento o cadena de suministro.
- Educación y divulgación: demostrar en charlas o talleres cómo un modelo de audio puede correr en el cliente con WebGPU sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: ~10,5 GB de repo; los paquetes suman 5.747.730.175 bytes en 113 payloads, por lo que se necesita espacio para la caché del navegador o del runtime.
- VRAM/ memoria gráfica: no disponible. El modelo base no publica huella de memoria en esta información; el DiT en FP16 (~3,02 GB de pesos) y el VAE FP16 (~0,17 GB) dan una cota mínima de pesos, a la que hay que sumar activaciones y buffers del runtime WebGPU.
- GPU: requiere un navegador con soporte WebGPU. No se especifican modelos concretos (A100, H100, RTX 4090) ni se documenta compatibilidad con GPUs integradas.
- Consumer GPU: no confirmado; la viabilidad depende de la implementación WebGPU del navegador y de la memoria disponible, no de una lista de GPU validada.
- Despliegue: runtime propio del port (`packages/acestep` de `fluidaudio-web`) sobre WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Distribución |
|---|---|---|---|---|---|
| ACE-Step 1.5 Turbo (WebGPU packages) | Paquetes de pesos para generación musical en navegador | no disponible | no disponible | MIT (empaquetado); pesos con términos upstream ACE-Step/Qwen | WebGPU, payloads con SHA-256 |
| ACE-Step/Ace-Step1.5 (upstream) | Modelo de generación musical original | no disponible | no disponible | términos upstream ACE-Step | Pesos originales en Hugging Face |
| Alternativas de generación musical open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones comparables de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo entrenado ni una model card técnica: es un espejo de artefactos de despliegue. Cualquier evaluación de calidad debe remitirse al modelo base ACE-Step 1.5.
- Licencia mixta: el empaquetado y el port son MIT, pero los pesos conservan los términos de ACE-Step y Qwen. Es obligatorio revisar `THIRD_PARTY_LICENSES` y las identidades de origen fijadas en cada manifiesto antes de un uso comercial.
- Dependencia fuerte de WebGPU: navegadores o equipos sin soporte WebGPU no podrán ejecutar el modelo; no se documentan fallbacks.
- Tamaño de descarga elevado (~10,5 GB) y 113 ficheros: impacto directo en tiempo de primera carga, caché y experiencia de usuario.
- Los prefijos están direccionados por contenido e son inmutables; actualizar el modelo implica nuevos prefijos y una nueva descarga, no un parche incremental documentado.
- El manifiesto directo excluye el material opcional de planner/semantic, por lo que algunas funciones del modelo base podrían no estar disponibles en este port.
- Riesgo de alucinación y sesgos: no documentados en esta información; aplican los del modelo base.
- Idiomas soportados no declarados; no se puede garantizar comportamiento multilingue en los prompts.
- Sin benchmarks, no hay evidencia publicada de calidad o fidelidad de audio respecto al modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FluidInference/ace-step-webgpu-models
- Modelo base: https://huggingface.co/ACE-Step/Ace-Step1.5
- Runtime del port: https://github.com/FluidInference/fluidaudio-web
- Demo original: https://acestep.narcotic.sh
