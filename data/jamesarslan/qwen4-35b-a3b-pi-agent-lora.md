# jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA

## Resumen

Qwen4-35B-A3B-Pi-Agent-LoRA es un adaptador LoRA publicado por James Arslan (usuario `jamesarslan`) sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El adaptador esta especializado en tareas de agente de codigo: llamada a herramientas, function calling, resolucion de issues en repositorios (estilo SWE-agent) y razonamiento multi-paso con modo de pensamiento. La version documentada en la model card es la v4.0, publicada el 9 de diciembre de 2026.

El modelo resuelve el problema de que un LLM base generico no sigue de forma fiable los esquemas de herramientas ni los bucles de reparacion de codigo en entornos reales. Para ello, el autor entrena 310 tensores siempre activos (rango 32, alpha 64, 42,33 millones de parametros) mediante una combinacion de destilacion sobre retroalimentacion de ejecucion (SDPO, con divergencia KL entre profesor y estudiante), asignacion asimetrica de credito por turno (EGCA) y anclaje KL dual que mantiene las trazas de razonamiento y las barreras de seguridad del modelo base.

Es relevante ahora porque demuestra que un adaptador de apenas 42 millones de parametros puede mejorar de forma medible el rendimiento de un MoE grande en tareas de agente, y porque el autor publica GGUFs cuantizados listos para `llama.cpp` con decodificacion especulativa MTP, lo que facilita el despliegue en hardware modesto. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; 310 tensores activos, r=32, alpha=64 |
| Parametros totales | 22.179.840 en el adaptador (safetensors); modelo base: 35B totales |
| Parametros activos | ~3B por token en el modelo base (MoE); 42,33M en el adaptador segun la model card |
| Longitud de contexto | No disponible de forma explicita; la evaluacion usa 8.192 posiciones |
| Tipos de cuantizacion | UD-IQ3_XXS hasta Q8_0 en los GGUFs publicados; UD-IQ4_XS usado en la evaluacion |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (repo separado con `mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts y atencion estandar, del que la informacion disponible no detalla la composicion exacta de expertos ni el numero de tokens de preentrenamiento. El LoRA entrena 310 tensores con rango 32 y alpha 64, todos ellos siempre activos y protegidos en cuantizacion Q8_0, lo que suma 42,33 millones de parametros entrenables. El entrenamiento parte directamente de la version v3.0 del adaptador en una unica etapa on-policy, evitando el colapso que el autor atribuye a las etapas secuenciales de RL posteriores.

Las innovaciones tecnicas declaradas son tres. Primero, SDPO (destilacion auto-supervisada a nivel de token): se recogen trayectorias disjuntas de fallo, retroalimentacion de tests y reparacion verificada en el entorno Pi 1.8.0, y se minimiza la KL exacta a nivel de token entre el profesor (que ve la retroalimentacion) y el estudiante (que no la ve), con peso `kl_w=1.5`. Segundo, EGCA (asignacion asimetrica de credito localizada por turno): se aplica un peso causal de 1,5x a los turnos fallidos rechazados, manteniendo ponderacion proporcional a tokens en los pases multiarchivo correctos. Tercero, anclaje KL dual: las trazas de razonamiento sanas se anclan a la v3.0 y las barreras de seguridad generales al modelo base original, lo que limita el olvido catastrofico. El autor indica que se hereda la aceleracion MTP del modelo base del 7 de diciembre sin reentrenamiento.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), con presupuesto de razonamiento configurable (recomendado 3072 o 2048 tokens).
- Llamada a herramientas y function calling: evaluado en las 7 divisiones de BFCL v3 con un 87,97% de acierto.
- Agente de codigo multiarchivo en Python, Rust, Java, TypeScript, Git y AWS, con reparacion iterativa a partir de retroalimentacion de tests.
- Razonamiento matematico: 79,00% en MATH-500.
- Generacion de codigo: 89,02% pass@1 en HumanEval+.
- Seguimiento de instrucciones estrictas: 78,37% en IFEval-541 en modo prompt-strict.
- Capacidades multimodales parciales: el repo GGUF incluye un proyector `mmproj-BF16.gguf`, aunque la model card no detalla el alcance de vision.
- Soporte de decodificacion especulativa MTP en `llama.cpp` (hasta 3 tokens borrador).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agente de resolucion de issues en repositorios: el modelo recibe el issue, explora el arbol de ficheros, aplica parches y verifica con tests. Su 88,33% de media en tres semillas sobre 20 repositorios poliglotas lo hace adecuado para pipelines de mantenimiento automatizado.
- Integracion en CI/CD para reparacion de tests fallidos: dado el log de fallo y el diff, el modelo genera el parche de correccion. La destilacion SDPO se entreno precisamente sobre trayectorias de fallo, retroalimentacion y reparacion verificada.
- Asistente de codigo con llamada a herramientas en IDE: el 87,97% en BFCL v3 y el 85,77% combinado con IFEval lo habilitan para invocar APIs externas, linters y compiladores dentro de un bucle de agente.
- Automatizacion de tareas de Git y AWS: el conjunto de evaluacion incluye repositorios de Git y AWS, por lo que el adaptador esta expuesto a flujos de control de versiones y operaciones sobre servicios cloud.
- Generacion de codigo en produccion con validacion estricta de formato: el 78,37% en IFEval-541 prompt-strict permite usarlo donde la salida debe respetar un esquema fijo, como generacion de JSON de configuracion o migraciones.
- Razonamiento matematico asistido en entornos educativos o de analisis: el 79% en MATH-500 lo hace viable para resolver problemas de nivel competitivo con verificacion humana.
- Despliegue local en estaciones de trabajo: los GGUFs cuantizados de IQ3_XXS a Q8_0 permiten ejecutar el modelo base con el adaptador en hardware de consumo mediante `llama.cpp`, sin depender de APIs externas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Live Pi 1.8.0 SWE multilingue, 3 semillas (N=60, thinking medio) | pass_rate | 88,33 |
| Live Pi 1.8.0, pico sobre 20 repos poliglotas (semilla 42) | pass_rate | 100,00 |
| BFCL v3, 7 divisiones (1.820 tareas, UD-IQ4_XS + LoRA v4.0) | accuracy | 87,97 |
| BFCL v3 + IFEval-541 combinado (2.361 tareas) | accuracy | 85,77 |
| IFEval-541 prompt-strict (541 tareas) | accuracy | 78,37 |
| HumanEval+ (164 tareas) | pass@1 | 89,02 |
| MATH-500 (200 tareas) | accuracy | 79,00 |
| Total agregado de 3.123 tareas publicas | accuracy | 83,80 |
| Perplejidad BFCL Tools a 8.192 posiciones (UD-IQ4_XS) | perplexity | 1,6461 (-3,83% frente al base) |

Comparativa interna declarada frente a versiones anteriores del mismo adaptador: la v4.0 pasa de 50/60 (83,3%) a 53/60 (88,3%) en el agregado de tres semillas, reduce los errores de herramienta de 12,3 a 10,3 y mejora MATH-500 de 77,0% a 79,0%. La variante FreeHand-LoRA v5 obtiene 53/60 en el mismo conjunto.

## Requisitos de hardware

- El adaptador solo pesa 2,1 GB en safetensors, pero requiere cargar el modelo base Qwen4-35B-A3B completo.
- Con cuantizacion UD-IQ4_XS, el modelo base ocupa aproximadamente 18-20 GB, por lo que cabe en GPUs de consumo con 24 GB de VRAM (RTX 3090, RTX 4090) y en configuraciones con RAM del sistema mediante offload.
- Con Q8_0 el peso se situa en torno a 35-37 GB, lo que exige una A100 de 40 GB, una H100 o varias GPUs de consumo en paralelo.
- La cuantizacion UD-IQ3_XXS reduce el requisito a unos 14-16 GB, viable en GPUs de 16 GB como la RTX 4080 o la RTX 4060 Ti de 16 GB.
- Opciones de despliegue: `llama.cpp` (recomendado por el autor, con decodificacion especulativa MTP y `--spec-draft-n-max 3`), Ollama a partir de los GGUFs, vLLM o TGI para el adaptador PEFT en safetensors.
- Parametros de servicio recomendados por el autor: `--presence-penalty 0.0`, `--reasoning-budget 3072` (o 2048), `--reasoning-budget-message`, temperatura 0,6 y `thinking=medium`.
- No se publican cifras de latencia ni de throughput en la informacion disponible, salvo el tiempo medio de ejecucion por episodio de agente (564,0 s para la v3.0 en el arnes de evaluacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-LoRA v4.0 | 35B totales / ~3B activos + 42,33M LoRA | No disponible (evaluado a 8.192) | 88,33% SWE 3 semillas; 87,97% BFCL v3; 89,02% HumanEval+ | Apache 2.0 | Hugging Face, GGUFs en repo separado |
| Qwen4-35B-A3B-Pi-Agent-LoRA v3.0 | Igual base, adaptador anterior | No disponible | 83,3% SWE 3 semillas; 12,3 errores de herramienta | Apache 2.0 | Hugging Face (version anterior) |
| Qwen4-35B-A3B-FreeHand-LoRA v5 | Igual base, adaptador alternativo del mismo autor | No disponible | 53/60 en `all40` 3 semillas; 2,16x mas rapido | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Referencia sin adaptador; perplejidad BFCL 1,7117 aprox. (inferida del -3,83%) | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks estan declarados por el autor y marcados como `verified: false`; no hay validacion independiente.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion en la generacion de parches y llamadas a herramientas, especialmente en esquemas JSON complejos; se recomienda validacion posterior.
- La ventana de contexto efectiva no se documenta; las pruebas se limitan a 8.192 posiciones, por lo que el comportamiento mas alla de esa longitud es desconocido.
- El uso de `--presence-penalty` distinto de 0,0 degrada la tasa de exito en codigo entre un 15% y un 20% segun las ablaciones del autor; es un parametro critico en produccion.
- Sin `--reasoning-budget` configurado, el modelo puede entrar en bucles infinitos de etiquetas think.
- El adaptador esta especializado en agentes de codigo; su rendimiento en conversacion general, creatividad o dominios no tecnicos probablemente sea inferior al del modelo base.
- La fecha de creacion (diciembre de 2026) y la nomenclatura Qwen4 no pueden contrastarse con fuentes independientes en la informacion disponible; conviene verificar la procedencia del modelo base antes de adoptarlo.
- Aunque la licencia es Apache 2.0, el modelo base Qwen4-35B-A3B tiene sus propios terminos que deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs cuantizados: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF
- Adaptador FreeHand-LoRA: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA
- Articulo tecnico del autor: https://jamesarslan.com/qwen4-pi-agent
