# dongnhdev/Qwen4-35B-A3B-DFlash2-vi-code-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-vi-code-GGUF es un fine-tune del "drafter" especulativo DFlash2 de cinco capas para el modelo Qwen4-35B-A3B, publicado por el usuario dongnhdev. No es un modelo de lenguaje autonomo: propone siete tokens por ciclo para que el modelo objetivo (Qwen4-35B-A3B) los verifique, y necesita acceder a sus embeddings, a su cabeza de salida y a sus estados ocultos. Su funcion es acelerar la decodificacion del modelo objetivo, no modificar su conocimiento.

El fine-tune se ha especializado en respuestas en vietnamita y en codigo, dos ambitos donde mejora la tasa de aceptacion del drafter original. El autor reporta ganancias de aproximadamente un 10 % en tokens aceptados por ciclo de verificacion para vietnamita y de un 1 a un 1,5 % en programacion, con resultados equivalentes en otros temas.

Los pesos se distribuyen en dos formatos: un GGUF cuantizado Q8_0 para el motor ds4 sobre Metal y los mismos pesos en BF16 safetensors. El repo ocupa 1,3 GB. El modelo se publica bajo licencia Apache-2.0 y esta pensado para usarse junto al checkpoint base RadixArk/Qwen4-35B-A3B-Dflash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DFlash2 de cinco capas, acoplado al modelo objetivo Qwen4-35B-A3B |
| Parametros totales | no disponible (el autor indica que el momento de datos no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) y BF16 (safetensors) |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0) y safetensors (BF16) |
| Vocabulario de borrador | 72.258 token ids (fichero opcional draft-vocab.txt) |
| Modelo base | RadixArk/Qwen4-35B-A3B-Dflash2 |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa de cinco capas disenado como complemento de Qwen4-35B-A3B. En cada ciclo propone siete tokens que el modelo objetivo debe verificar, de modo que solo requiere la verificacion en paralelo de estas propuestas en lugar de la generacion autoregresiva completa. Como no tiene embedding ni cabeza de salida propios, reutiliza los del modelo objetivo. El checkpoint base se asocia a la familia Qwen3/Qwen4 y al sistema de tuens DFlash2, orientado a acelerar la decodificacion en Metal mediante el motor ds4.

El entrenamiento se realizo sobre aproximadamente 1,4 millones de tokens de respuestas generadas por el propio modelo objetivo (Qwen4-35B-A3B en cuantizacion UD-Q4_K_M) a partir de prompts sinteticos: unos 1.400 de vietnamita, 540 de programacion y 410 de otros temas. Un tercio de los prompts de programacion mas recientes citan fragmentos cortos de codigo abierto. La funcion de perdida combina los tokens duros del objetivo con su distribucion suave a temperatura 0,6, sobre bloques de ocho tokens. El proceso consto de un fine-tune en vietnamita con regularizacion del 20 % hacia los pesos publicados, seguido de 1.200 pasos en los que la mitad de los bloques provienen de respuestas de programacion.

## Capacidades

- Generacion especulativa de borradores: propone siete tokens por ciclo para verificacion del modelo objetivo.
- Optimizacion de respuestas en vietnamita (mejora de aproximadamente un 10 % en tokens aceptados por ciclo frente al drafter publicado).
- Optimizacion de respuestas en codigo y programacion (mejora de aproximadamente 1 a 1,5 %).
- Aceleracion de agentes con tool calling: el autor reporta unos 117 tokens/s en turnos de agente con 12.000 tokens de contexto y temperatura 0,6.
- No modifica el conocimiento del modelo objetivo; mantiene su precision en evaluaciones de codigo, razonamiento, conocimiento en vietnamita y seguimiento de instrucciones.
- Funciona como componente de un motor de inferencia (ds4) y no de forma autonoma.
- Reutiliza el vocabulario y la cabeza de salida del modelo objetivo; no dispone de capacidades propias de vision, audio o tool calling.

## Casos de uso

- Aceleracion de inferencia en produccion: usar el drafter junto a Qwen4-35B-A3B en el motor ds4 sobre Metal para elevar el throughput de decodificacion de 72 a 117 tokens/s en un M5 Pro, lo que reduce coste y latencia por peticion.
- Asistentes de programacion en vietnamita: al estar optimizado para respuestas de codigo y vietnamita, resulta adecuado para entornos de IDE o chat tecnico donde la tasa de aceptacion especulativa es mayor.
- Despliegue de agentes con tool calling: su rendimiento en turnos de agente con 12.000 tokens de contexto (aproximadamente 117 tokens/s) lo hace apto para flujos multi-paso con herramienta.
- Servidor de bajo consumo en hardware Apple: el fichero GGUF Q8_0 esta disenado para el motor ds4 con backend Metal, permitiendo aceleracion especulativa en equipos con GPU Apple.
- Evaluacion de mejoras de decodificacion especulativa en investigacion: el checkpoint sirve para reproducir el esquema DFlash2 y comparar la tasa de aceptacion con el drafter base.
- Reduccion de coste de inferencia en entornos de QA en vietnamita: la mejora del 10 % en tokens aceptados se traduce en menos ciclos de verificacion y menor consumo de computo.
- Experimentos de fine-tune de drafters especulativos: al publicar los pesos en BF16 safetensors y el vocabulario de borrador, permite realizar ajustes adicionales sobre el drafter base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas de aceptacion especulativa en prompts reservados, reejecutados fuera de linea:

| Metrica | Cambio frente al drafter publicado |
|---|---:|
| Tokens aceptados por ciclo, vietnamita | aproximadamente +10 % |
| Tokens aceptados por ciclo, programacion | aproximadamente +1 a +1,5 % |
| Tokens aceptados por ciclo, otros temas | dentro del 1 % |

Rendimiento del sistema completo en un M5 Pro (GPU de 20 nucleos, 64 GB), servidor, una peticion, mediana sobre aproximadamente 470 respuestas:

| Configuracion | Tokens/s |
|---|---:|
| ds4 con capa MTP integrada | 72 |
| ds4 con este drafter DFlash2 | 117 |
| Ejercicios de programacion (con drafter) | 199 (frente a 79) |
| Preguntas en vietnamita (con drafter) | 123 (frente a 79) |

La precision medida es equivalente dentro de la variabilidad habitual: codigo 64/67 en ambos casos, razonamiento 42/44 en ambos, conocimiento en vietnamita 30/30 en ambos y seguimiento de instrucciones 163 frente a 166 de 200 (con capa MTP frente a DFlash2 respectivamente).

## Requisitos de hardware

- VRAM estimada para el drafter: no disponible de forma explicita; el repo ocupa 1,3 GB y el GGUF es Q8_0, por lo que el drafter requiere un espacio reducido adicional sobre el modelo objetivo.
- Requisito adicional: el modelo objetivo Qwen4-35B-A3B debe estar cargado (en la evaluacion del autor, UD-Q4_K_M), por lo que la VRAM total depende del checkpoint objetivo.
- GPU recomendadas: el autor lo ha medido en una GPU Apple M5 Pro de 20 nucleos con 64 GB a traves del motor ds4 y backend Metal; no hay datos de GPU NVIDIA publicados.
- Compatibilidad con consumer GPU: cabe en memoria junto al modelo objetivo en un Apple Silicon con memoria unificada de 64 GB; no hay datos para GPU consumer de NVIDIA.
- Opciones de despliegue: motor ds4 con Metal (commit `1b1a94dd` o posterior; carga tambien en `fcf31f7d` con penalizacion de rendimiento). El safetensors no se ha probado en SGLang ni en vLLM.
- Latencia y throughput estimados en el entorno medido: 117 tokens/s en el sistema completo con este drafter frente a 72 tokens/s con la capa MTP integrada, con aproximadamente 470 respuestas evaluadas, y 117 tokens/s en turnos de agente con 12.000 tokens de contexto y temperatura 0,6.

## Comparativa con modelos similares

| Modelo | Rol | Tamano/distribucion | Licencia | Contexto | Rendimiento relevante |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-vi-code-GGUF (este) | Drafter especulativo DFlash2 afinado para vietnamita y codigo | 1,3 GB, GGUF Q8_0 y safetensors BF16 | Apache-2.0 | no disponible | 117 tokens/s en M5 Pro; +10 % en vietnamita frente al drafter base |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash2 publicado | no disponible | Apache-2.0 (segun el ficha del base) | no disponible | Base del fine-tune; sirve de referencia |
| Capa MTP integrada en ds4 | Prediccion especulativa multienvio integrada en el motor | no disponible | no disponible | no disponible | 72 tokens/s en M5 Pro, frente a 117 del DFlash2 |
| Qwen4-35B-A3B (modelo objetivo) | Modelo generador objetivo | no disponible | no disponible | 12.000+ tokens en la evaluacion reportada | Es el modelo que se acelera, no un comparador directo |

No se dispone de mas modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: necesita embedding, cabeza de salida y estados ocultos del modelo objetivo; no puede sustituir a Qwen4-35B-A3B.
- Los resultados se han medido unicamente sobre la variante UD-Q4_K_M del objetivo y en Metal; no hay validacion en otro hardware o cuantizacion.
- La ganancia es menor en prosa con contexto largo: aproximadamente 1,2 a 1,3 veces frente a 1,5 en casos normales.
- En decodificacion greedy, la redaccion puede diferir respecto a decodificacion de un token cuando dos tokens tienen puntuaciones muy cercanas, debido al redondeo del modelo objetivo.
- Alcance linguistico limitado: solo vietnamita e ingles, con mas enfasis en vietnamita; el drafter no tiene capacidades propias de razonamiento, vision o audio.
- Riesgo de alucinacion: al ser un drafter, el comportamiento generativo real lo determina el modelo objetivo; el drafter solo propone tokens que luego se verifican.
- Restricciones de licencia: el drafter cumple Apache-2.0 segun el autor, pero debe revisarse tambien la licencia del checkpoint base y del modelo objetivo para uso comercial.
- Herramienta de despliegue especifica: requiere el motor ds4 en commits concretos (`1b1a94dd` o posterior); las builds previas tienen penalizaciones de rendimiento y fallos derivados del arranque por launchd.
- Archivos safetensors sin validar en SGLang ni vLLM; su uso en esos motores no esta probado.
- No se han publicado datos verificables de parametros totales o activos del drafter; el autor indica que el conteo de parametros no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dongnhdev/Qwen4-35B-A3B-DFlash2-vi-code-GGUF
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor ds4 (Metal): https://github.com/dongnh311/ds4-metal-qwen
- Documentacion de decodificacion especulativa en ds4: `docs/SPECULATIVE_DECODING.md` (dentro del repositorio de ds4)
- Ficheros del repo: `Qwen4-35B-A3B-DFlash2-vi-code-Q8_0.gguf`, `Qwen4-35B-A3B-DFlash2-draft-vocab.txt`, `model.safetensors`, `config.json`
