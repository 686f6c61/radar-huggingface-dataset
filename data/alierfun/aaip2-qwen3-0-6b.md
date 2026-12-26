# AliErfun/AAIP2-Qwen3-0.6B

## Resumen

AAIP2-Qwen3-0.6B es un derivado del modelo Qwen3-0.6B de Qwen que empaqueta un nucleo cuantizado en formato GGUF (Q4_K_M) junto con un adaptador LoRA de rango 4 denominado critic, entrenado por AliErfun sobre CPU. El paquete esta pensado como una implementacion compacta para inferencia local: el nucleo es autocontenido (396.704.608 bytes) y el critic se aplica como adaptador seleccionable en host, no fusionado de forma silenciosa en el modelo de chat. La libreria declarada es llama-cpp-python y los idiomas soportados son persa (fa) e ingles (en).

El autor documenta un entrenamiento completado con SFT4487, DPO offline3229 y actualizaciones del critic (SFT840 y DPO3229), con sumas de verificacion y un manifiesto incluidos. Sin embargo, la propia model card advierte explicitamente de que la calidad semantica, la seguridad y la compatibilidad con ARMv7/32 bits no estan certificadas, y que las pruebas reales mostraron respuestas repetitivas, citas omitidas y afirmaciones historicas no respaldadas.

Su relevancia es limitada pero concreta: es un ejemplo de despliegue ultracompacto (repo de 0,4 GB) con un patron de verificacion en host (recuperacion forzada por codigo, no por confianza en llamadas generadas) y un adaptador critic separado para revision de evidencia. No debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivado de Qwen3-0.6B (transformer) cuantizado en GGUF; adaptador LoRA de rango 4 como critic |
| Parametros totales | No disponible de forma verificada (modelo base Qwen3-0.6B; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (nucleo); LoRA en rango 4 (critic) |
| Idiomas soportados | Persa (fa), ingles (en) |
| Licencia | No disponible (no se declara licencia nueva; aplica la del modelo base, sin auditoria legal completa) |
| Formato de pesos | GGUF (nucleo 396.704.608 bytes; critic 2.309.728 bytes) |

## Arquitectura y entrenamiento

El paquete parte de Qwen/Qwen3-0.6B y se distribuye como dos artefactos GGUF: un nucleo fusionado cuantizado en Q4_K_M y un adaptador LoRA de rango 4 llamado AAIP2-Critic, que se aplica sobre ese nucleo y no funciona de forma independiente. El autor indica que el entrenamiento se realizo en CPU e incluye SFT4487, DPO offline3229, y actualizaciones del critic con SFT840 y DPO3229. Se incluyen archivos sidecar SHA256 y un manifiesto.

Las innovaciones tecnicas destacables son de proceso mas que de arquitectura: el entrenamiento completado y los checksums estan verificados, mientras que la calidad semantica, la seguridad y la compatibilidad ARMv7/32-bit quedan explicitamente sin certificar. La aplicacion complementaria aplica recuperacion (retrieval) en codigo del host en lugar de confiar en llamadas generadas por el modelo.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF para inferencia local.
- Soporte declarado de dos idiomas: persa e ingles.
- Funcionamiento con llama-cpp-python como libreria de inferencia.
- Uso de un adaptador critic opcional (LoRA rango 4) para revision de evidencia en el host.
- Integracion con una aplicacion web que ejecuta los mismos pesos en el navegador del usuario (no inferencia en GPU de Cloudflare).
- Recuperacion de fragmentos y citas gestionada por codigo del host como mecanismo de contencion.
- Compatibilidad con tool calling: el autor advierte que un modelo de este tamano puede emitir llamadas malformadas; no hay certificacion de calidad.

## Casos de uso

- Asistente local de bajo peso para pruebas de despliegue con llama-cpp-python en equipos con recursos limitados: el repo de 0,4 GB y el GGUF Q4_K_M permiten cargar el modelo sin GPU dedicada, aunque sin garantias de calidad.
- Revision de evidencia en un pipeline propio: el adaptador critic se puede seleccionar de forma separada para puntuar o revisar respuestas frente a fragmentos recuperados, sin fusionarlo en el nucleo de chat.
- Demostracion educativa de busqueda con recuperacion (search-grounded): la aplicacion de ejemplo fuerza la recuperacion en el host y muestra extractos de busqueda como respaldo, lo cual sirve para ilustrar el patron de contencion.
- Pruebas de inferencia en navegador: la aplicacion web ejecuta los mismos pesos localmente, util para validar el flujo de carga y la interfaz sin coste de servidor.
- Prototipado de conversacion multilingue persa/ingles: con la advertencia de que las pruebas reales mostraron frases repetitivas y citas omitidas en persa.
- Evaluacion comparativa de tecnicas de alineacion en modelos pequenos: permite estudiar el efecto de SFT y DPO en un derivado de 0.6B y la separacion nucleo/critic.
- Base para experimentos de verificacion mediante puerta de formato limitada y respaldo de extractos, dado que el autor incluye ese mecanismo en su aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el nucleo GGUF ocupa 396.704.608 bytes (~0,4 GB) en disco y el adaptador critic 2.309.728 bytes (~2,3 MB). El requisito de VRAM depende de la cuantizacion y del backend, pero no se infiere tamano de pesos a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible. El autor indica entrenamiento en CPU y ejecucion en navegador con RAM y almacenamiento suficientes.
- Cabe en GPU de consumo: probablemente si, dado el tamano del archivo GGUF Q4_K_M de ~0,4 GB, aunque no hay datos verificados de VRAM.
- Opciones de despliegue: llama-cpp-python (libreria declarada); la model card no documenta soporte verificado de vLLM, Ollama o TGI.
- Latencia y throughput: no disponible.
- Compatibilidad ARMv7/32-bit: explicitamente no certificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AAIP2-Qwen3-0.6B | 0.6B base (sin verificar) | No disponible | Sin benchmarks publicados; calidad no certificada | No disponible | GGUF en Hugging Face + Space + app web |
| Qwen/Qwen3-0.6B (base) | 0.6B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros derivados GGUF de 0.6B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Calidad semantica no certificada: el autor declara que el modelo no esta validado en calidad ni aprobado para produccion.
- Alucinacion: una prueba real en ingles produjo citas pero incluyo afirmaciones historicas no respaldadas; una prueba en persa genero frases irrelevantes o repetitivas y omitio citas.
- Llamadas a herramientas malformadas: los modelos pequenos pueden emitir tool calls incorrectas.
- Seguridad no certificada: no hay evaluacion de seguridad documentada.
- Licencia: no se declara una licencia nueva y en blanket; aplica la del modelo base, sin auditoria legal completa de obligaciones de las fuentes de entrenamiento.
- Idiomas: solo persa e ingles; no hay soporte documentado de espanol ni de otros idiomas.
- Compatibilidad: ARMv7/32-bit no certificada.
- Datos: no se publican datasets sin procesar, contenido de conversaciones privadas, tokens de acceso ni estado del optimizador; no es posible reproducir el entrenamiento.
- La puerta de formato y el respaldo de extractos de busqueda de la aplicacion son limitados y no constituyen un verificador semantico de verdad.
- La recuperacion se aplica en codigo del host, no debe confiarse en las llamadas generadas por el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AliErfun/AAIP2-Qwen3-0.6B
- Space de chat: https://huggingface.co/spaces/AliErfun/AAIP2-Chat
- Aplicacion web (ejecucion en navegador): https://aaip2-research.mkm-agent.workers.dev
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
