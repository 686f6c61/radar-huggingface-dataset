# loom-draft/turintech-gemma-4-E2B-it-Artemis-loom

## Resumen

`loom-draft/turintech-gemma-4-E2B-it-Artemis-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `turintech/gemma-4-E2B-it-Artemis-GGUF`, en concreto la cuantizacion `Q3_K_L`. El autor del paquete es `loom-draft`, y el modelo subyacente es un fine-tune de la familia Gemma 4 (variante E2B, orientada a eficiencia) publicado por Turintech bajo el alias Artemis. El paquete no contiene pesos nuevos: es un artefacto de portabilidad que traduce el GGUF original a programas ejecutables sobre el runtime Loom de ROCm (hrx-system) para GPUs AMD, con foco en el APU Strix Halo (gfx1151).

La relevancia de este artefacto es de infraestructura mas que de modelado: permite servir el checkpoint Gemma 4 E2B cuantizado en Q3_K_L sobre hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), sin depender de llama.cpp. El paquete se publica como borrador de runtime (commit `c78994a957` de loom-port contra `4804a0259e` de hrx-system) y declara explicitamente que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo.

Las cifras de rendimiento y las puertas de correccion (`golden`, `kl`, `agent`, `sampling`, etc.) aparecen como "not yet re-measured" en la tarjeta, por lo que no hay evidencia publicada de calidad ni de velocidad frente a llama.cpp en Strix Halo. El repo ocupa 0.0 GB, lo que sugiere que los pesos se resuelven en tiempo de despliegue via `loom-fetch` desde el repo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; detalles de arquitectura no publicados en la informacion proporcionada) |
| Parametros totales | no disponible (la nomenclatura E2B sugiere ~2B efectivos, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q3_K_L (GGUF de origen); el paquete Loom no recuantiza |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | compatible con OpenAI `/v1/chat/completions` |
| Plataforma objetivo | AMD ROCm / hrx-system; Strix Halo (gfx1151) |
| Vision / audio | no soportado por Loom (el modelo upstream si los tiene) |
| Tool calling / thinking | no determinado en la tarjeta |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: la tarjeta del paquete Loom solo describe el proceso de empaquetado, no el entrenamiento. El checkpoint de origen es `turintech/gemma-4-E2B-it-Artemis-GGUF` (revision `58a5dbc`), un fine-tune de la familia Gemma 4 en su variante E2B, orientada a eficiencia, y el sufijo `-it` indica ajuste por instrucciones. No se detallan numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del artefacto es el propio pipeline de portabilidad: `loom-port` (commit `c78994a957`) genera programas `.loom` y kernels a partir del GGUF sin intervencion de un LLM en el bucle, y los ejecuta sobre `loom-serve` con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (pool de memoria preasignado). El paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) disenadas para comparar la salida token a token con la referencia de llama.cpp sobre el mismo GGUF, pero ninguna tiene medicion registrada en esta publicacion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Capacidad multimodal (imagen y audio) presente en el modelo upstream, pero **no soportada** por el runtime Loom segun la tarjeta.
- Tool calling: estado "not determined" en la tarjeta; existe una puerta `agent` para validar bucles multi-turno de llamadas a herramientas, sin medicion registrada.
- Razonamiento / thinking: estado "not determined"; no hay modo de esfuerzo de razonamiento (`reasoning effort` no aplicable).
- Decodificacion especulativa: no aplicable en este paquete.
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "not determined", con puerta `sampling` sin medir.
- Capacidades multilingues: no disponible.

## Casos de uso

- **Servicio local de chat sobre APU AMD Strix Halo**: desplegar `loom-serve` con el paquete y exponer un endpoint `/v1/chat/completions` para asistentes personales o prototipos en un Ryzen AI Max+ 395, aprovechando el pool de memoria fijo y la espera activa de finalizaciones GPU para reducir latencia por peticion.
- **Prototipado de pipelines compatibles con OpenAI en hardware AMD**: al hablar el mismo protocolo que OpenAI, permite sustituir un cliente existente por el endpoint local sin reescribir integraciones, util para equipos que validan flujos de agentes antes de pasar a GPUs de datacenter.
- **Evaluacion de portabilidad de GGUF a Loom**: el paquete sirve como banco de pruebas para comparar la salida de Loom frente a llama.cpp sobre el mismo checkpoint Q3_K_L, usando las puertas `golden`, `compare` y `kl` una vez que se midan.
- **Generacion de texto con contexto largo en local**: con 40.960 tokens de ventana, es adecuado para resumir documentos extensos, analizar contratos o mantener conversaciones multi-turno con historial amplio en un equipo de sobremesa con APU AMD.
- **Investigacion sobre runtimes alternativos a llama.cpp**: util para quienes estudian la generacion automatica de kernels y la fidelidad numerica de runtimes de inferencia (comparacion de log-probs top-5, distribucion del primer token, lectura de logits en host).
- **Integracion con Lemonade**: la tarjeta documenta `lemonade pull loom-draft/turintech-gemma-4-E2B-it-Artemis-loom` como via de instalacion, pensada para gestores de modelos locales en escritorio; util para desplegar el modelo en entornos de desarrollo sin configurar manualmente `loom-fetch` y `loom-serve`.
- **Cuantizacion agresiva para memoria limitada**: al partir de Q3_K_L, el paquete esta pensado para escenarios donde no cabe una cuantizacion de 4 o 5 bits, como portatiles o APUs con memoria unificada compartida con el sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la tarjeta. Como referencia orientativa, un checkpoint de ~2B parametros en Q3_K_L ocupa del orden de 1-1,5 GB de pesos, pero el paquete no publica cifras de memoria del pool.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm / hrx-system. Es la unica plataforma mencionada.
- **Consumer GPU**: no se documenta soporte para GPUs NVIDIA ni para Radeon discretas; el runtime es especifico de ROCm y del backend `amdgpu://`.
- **Opciones de despliegue**: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte que la version publicada no sirve este paquete y hay que compilar desde el commit `c78994a957` de loom-port con Bazel) y Lemonade (`lemonade pull`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles; no hay mediciones publicadas.
- **Concurrencia**: 1 peticion concurrente segun la tarjeta.
- **Memoria**: opcion `--pool_backing=fixed` para comprometer el pool por adelantado; `completion_spin_ns=4294967295` para espera activa (consume CPU mientras hay trabajo GPU en vuelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/turintech-gemma-4-E2B-it-Artemis-loom` | no disponible (base E2B) | 40.960 tokens | Loom / hrx-system (AMD) | MIT | Borrador de runtime; requiere compilar loom-serve |
| `turintech/gemma-4-E2B-it-Artemis-GGUF` | no disponible (base E2B) | no disponible | llama.cpp y compatibles GGUF | MIT (heredada) | Publicado en HF |
| Gemma 4 E2B-it (upstream Google) | no disponible | no disponible | Multiples | Terminos de Gemma (no confirmado en la informacion) | Publicado por Google |

La comparativa con alternativas de la misma categoria (otros GGUF de ~2B en Q3_K_L, como Llama 3.2 3B o Qwen 2.5 3B) no esta disponible en la informacion proporcionada. La diferencia principal frente al GGUF base es el runtime: Loom apunta a AMD ROCm con kernels generados, mientras que el GGUF base se sirve con llama.cpp en cualquier plataforma.

## Limitaciones y advertencias

- **Estado de borrador**: el paquete procede de un commit de loom-port (`c78994a957`) con backports de runtime; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlo. En produccion exige compilar `loom-serve` desde ese commit.
- **Sin evidencia de correccion**: todas las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, `vision`, `consistency`, `spec`, `logits`, `decision`) figuran como "not yet re-measured"; no hay garantia publicada de que la salida coincida con llama.cpp.
- **Sin mediciones de rendimiento**: no hay datos de latencia ni throughput en Strix Halo; no se puede comparar con llama.cpp.
- **Multimodalidad deshabilitada**: el modelo upstream soporta imagen y audio, pero Loom no; no usar para tareas de vision o audio.
- **Tool calling y thinking sin determinar**: no se ha verificado el soporte de function calling ni de modo de razonamiento; no asumir su funcionamiento en agentes.
- **Concurrencia limitada**: 1 peticion concurrente, lo que descarta escenarios de servidor con carga paralela.
- **Contexto y salida acotados por preset**: 40.960 tokens de entrada y 4.096 de salida; no se documenta si el modelo base soporta mas.
- **Riesgo de alucinacion y sesgos**: no hay informacion especifica sobre sesgos del fine-tune Artemis ni evaluaciones de seguridad; al ser un modelo de ~2B en cuantizacion Q3_K_L, cabe esperar degradacion frente a cuantizaciones mayores.
- **Licencia MIT**: permisiva para uso comercial, pero conviene verificar que el checkpoint base de Turintech y el modelo Gemma subyacente no impongan restricciones adicionales no reflejadas en la tarjeta.
- **Dependencia de plataforma**: solo AMD ROCm / gfx1151 documentado; no hay soporte declarado para NVIDIA, CPU ni otras GPUs AMD.
- **Repo de 0.0 GB**: los pesos no estan en el repo del paquete; se resuelven via `loom-fetch` desde el repo base, lo que anade una dependencia de red en el despliegue.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/turintech-gemma-4-E2B-it-Artemis-loom
- Checkpoint base GGUF: https://huggingface.co/turintech/gemma-4-E2B-it-Artemis-GGUF
- Repositorio loom-port (commit referenciado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
