# agostino-code/Qwen4-35B-A3B-DSpark24-v20-Infernix

## Resumen

Qwen4-35B-A3B-DSpark24-v20-Infernix es un conjunto de cuatro borradores (drafters) especializados para decodificacion especulativa del modelo objetivo Qwen4-35B-A3B en su variante NVFP4-FastQ-RHT16-Infernix. Lo publica el usuario agostino-code y se distribuye bajo licencia Apache 2.0. No es un modelo generativo autonomo, sino un componente auxiliar que acelera la inferencia del modelo base prediciendo tokens candidatos que el modelo objetivo verifica en paralelo.

El artefacto se compone de cuatro ficheros `.infernix` de 2.654.461.952 bytes cada uno: un drafter principal (Deep), que actua como `--draft-model`, y tres especialistas residentes (Think, Go y WebPy) que se cargan en un pool configurable. El componente y el prefijo de parametros es `dspark`, y requiere el motor Infernix en la rama `feat/dspark` con el flag `--spec dspark`. La relevancia actual radica en que la decodificacion especulativa es una de las tecnicas mas extendidas para reducir la latencia de modelos MoE grandes sin degradar la calidad de salida.

La informacion disponible no incluye detalles sobre la arquitectura interna de los borradores, el dataset de entrenamiento ni los idiomas soportados; la model card se limita a describir el rol de cada fichero, el procedimiento de instalacion y la procedencia de los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borradores de decodificacion especulativa (componente `dspark`) para un modelo objetivo MoE Qwen4-35B-A3B; arquitectura interna no disponible |
| Parametros totales | No disponible (cada fichero `.infernix` ocupa 2.654.461.952 bytes en formato NVFP4) |
| Parametros activos | No disponible (el modelo objetivo es A3B, es decir, 3B activos; los borradores no detallan su conteo) |
| Longitud de contexto | Hasta 1M tokens en el preset global agentico (contexto del objetivo, no del drafter) |
| Tipos de cuantizacion | NVFP4 (segun el nombre de los ficheros); KV cache en fp8 en el preset recomendado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix) con `.conversion.json` adyacente de procedencia |

## Arquitectura y entrenamiento

Los cuatro ficheros son borradores de decodificacion especulativa, no modelos completos. El mecanismo subyacente es la decodificacion especulativa: el drafter propone una secuencia de tokens candidatos y el modelo objetivo (Qwen4-35B-A3B-NVFP4-FastQ-RHT16-Infernix) los verifica en una sola pasada, aceptando el prefijo correcto y corrigiendo el primer token discrepante. Esto reduce el numero de pasos autorregresivos necesarios y, por tanto, la latencia, sin alterar la distribucion de salida del modelo objetivo.

La model card indica que los companions fueron migrados al componente `dspark` desde los drafters ALDRISE Q4-DSpark-24 v20 v20 Deep/Think/Go/WebPy. El preset global agentico emplea auto K, n-gram 31, lm-head-draft, contexto de 1M y KV en fp8. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. La model card afirma explicitamente que estos companions no modifican el comportamiento de rechazo ni de alineacion del modelo objetivo.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa sobre el modelo objetivo Qwen4-35B-A3B.
- Cuatro roles especializados: Deep (drafter principal), Think (razonamiento), Go (codigo en Go) y WebPy (desarrollo web en Python).
- Pool de especialistas residentes activable por defecto; desactivable con `INFERNIX_DSPARK_POOL=""` para ejecutar solo el drafter Deep.
- Integracion con el motor Infernix mediante `--spec dspark --draft-model ...`.
- Soporte de contexto extendido (hasta 1M tokens) en el preset agentico, heredado de la configuracion del objetivo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues propias de los borradores; estas dependen del modelo objetivo.

## Casos de uso

- Servicio de inferencia de baja latencia para Qwen4-35B-A3B: desplegar el drafter Deep junto al objetivo para reducir el tiempo por token en entornos de produccion donde la latencia es critica.
- Razonamiento multi-paso con el especialista Think: activar el pool residente para tareas de cadena de pensamiento donde el patron de tokens del especialista Think mejora la tasa de aceptacion.
- Generacion de codigo en Go con el especialista Go: usar el pool para pipelines de generacion de codigo backend donde los tokens de Go son frecuentes.
- Desarrollo web en Python con el especialista WebPy: acelerar la generacion de codigo de frameworks web en Python en asistentes de programacion.
- Agentes autonomos con contexto largo: el preset global agentico con 1M de contexto y KV en fp8 permite mantener conversaciones y trazas de agente extensas con menor latencia.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: usar los cuatro borradores como banco de pruebas para medir tasas de aceptacion y throughput frente a otros esquemas.
- Despliegue en hardware GB10: la etiqueta `gb10` sugiere optimizacion para plataformas con esa GPU, util en entornos de borde o estaciones de trabajo compactas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Cada fichero `.infernix` ocupa aproximadamente 2,47 GiB (2.654.461.952 bytes) en NVFP4; el pool completo de cuatro especialistas sumaria unos 9,9 GiB adicionales al modelo objetivo.
- GPU recomendadas: no se especifican; la etiqueta `gb10` apunta a plataformas GB10 (NVIDIA Grace Blackwell). El modelo objetivo NVFP4 requiere GPUs con soporte de FP4 (Blackwell o superior).
- Compatibilidad con GPU de consumo: no disponible; NVFP4 no es ejecutable en GPUs anteriores a Blackwell sin conversion.
- Opciones de despliegue: exclusivamente el motor Infernix (rama `feat/dspark`) con `./install.sh` y los presets incluidos (`qwen4-35b-a3b-dspark24-v20-deep-nvfp4-1m.sh`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de decodificacion especulativa ni datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los borradores dependen del modelo objetivo concreto `eugene-kamenev/Qwen4-35B-A3B-NVFP4-FastQ-RHT16-Infernix`; no son intercambiables con otros objetivos sin reentrenamiento o reconversion.
- Requieren el motor Infernix en la rama `feat/dspark`; no hay compatibilidad documentada con otros runtimes.
- El formato `.infernix` es propietario y no es directamente convertible a safetensors o GGUF segun la informacion disponible.
- Al ser borradores de decodificacion especulativa, no producen salida final por si mismos; la calidad de la respuesta depende integramente del modelo objetivo.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas propias; estos heredan del objetivo.
- La licencia Apache 2.0 permite uso comercial, pero la cadena de modelos base (eugene-kamenev y, presumiblemente, Qwen) debe verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se especifica el pipeline ni los idiomas soportados en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/agostino-code/Qwen4-35B-A3B-DSpark24-v20-Infernix
- Modelo base: https://huggingface.co/eugene-kamenev/Qwen4-35B-A3B-NVFP4-FastQ-RHT16-Infernix
- Repositorio Infernix: https://github.com/Wallawalla47/Infernix
- Changelog GB10: https://github.com/Wallawalla47/Infernix (seccion de changelog referenciada en la model card)
