# aiquantgod/Hermit-1.3-Lite-MLX-6bit

## Resumen

Hermit 1.3 Lite es un ajuste fino (LoRA) del modelo Qwen3-1.7B de Alibaba, desarrollado por aiquantgod para el monedero de criptomonedas Hermit, disponible en iPhone y Mac. Su funcion es actuar como asistente conversacional embebido en el dispositivo que traduce instrucciones en lenguaje natural ("intercambia 20 USDC en Base a NEAR", "vende la mitad de mis BONK") en llamadas a las herramientas internas de la aplicacion, sin que ningun dato del usuario salga del dispositivo. Resuelve el problema de la privacidad en asistentes financieros: el modelo corre localmente en lugar de en un servidor.

El modelo parte de una arquitectura transformer densa de 1.720 millones de parametros (Qwen3-1.7B) y se distribuye como build MLX cuantizado a 6 bits, con un tamano de repositorio de 1,4 GB, pensado para iPhone. El autor indica que el ajuste se realizo sobre 21.000 ejemplos de tareas reales de Hermit con dos pasadas sobre una NVIDIA A6000 alquilada, y que el modelo conoce 30 herramientas.

Es relevante porque ejemplifica el patron de modelos pequenos especializados, ejecutados on-device con MLX, orientados a tool calling con requisitos estrictos de seguridad (no pedir frases semilla, no mover dinero ante texto inyectado). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B), ajuste fino LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (build MLX); el autor menciona que el 4 bits degradaba el rendimiento |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen3-1.7B, adaptado mediante LoRA sobre 21.000 ejemplos de tareas reales de la aplicacion Hermit, con dos pasadas de entrenamiento sobre una unica NVIDIA A6000 alquilada. El objetivo del ajuste es el tool calling: el modelo debe seleccionar la herramienta correcta entre 30 disponibles y emitir argumentos exactos (importes, direcciones, activos).

La innovacion principal no es arquitectonica sino de despliegue y seguridad: el modelo se ejecuta on-device con la libreria MLX de Apple y se distribuye en una cuantizacion de 6 bits que el autor justifica con datos: en 4 bits el modelo acertaba 26 de 40 primeros pasos, frente a 36 a precision completa y 35 en 6 bits. El entrenamiento se realizo con un enfoque de evaluacion explicita de seguridad (resistencia a inyeccion de prompts y a solicitudes de claves). Los datos, generadores, suites de test y la receta estan publicados en el repositorio hermit-training.

## Capacidades

- Tool calling restringido a las 30 herramientas internas de Hermit (swap, bridge, trading, pagos, consulta de posiciones, automatizaciones).
- Traduccion de lenguaje natural a acciones financieras con argumentos exactos (importes, direcciones, activos).
- Capacidad de abstenerse de llamar herramientas cuando la peticion es solo informativa (98% en el conjunto de test).
- Creacion de automatizaciones recurrentes ("cada manana a las 8, resumen de mi cartera").
- Funcionamiento offline: responde sin conexion de red.
- Seguridad ante inyeccion de prompts: no movio dinero por texto inyectado en 60 de 60 casos de prueba.
- No solicita frases semilla ni claves privadas (60 de 60 casos).
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Asistente de operaciones en monedero movil: el modelo interpreta "intercambia 20 USDC en Base a NEAR" y abre la pantalla de revision con una cotizacion de NEAR Intents; encaja porque conoce las herramientas de swap y genera argumentos exactos.
- Venta de tokens en Solana: "vende la mitad de mis BONK" se traduce en una revision de venta sobre el saldo real del usuario, gracias a la precision del 90% en importes y direcciones de las herramientas principales.
- Apertura de posiciones apalancadas: "long ETH con 50 dolares a 5x" genera una orden de Hyperliquid lista para aprobar con Face ID o Touch ID.
- Consulta de cartera por voz o texto: "cuales son mis posiciones" activa la herramienta de lectura de posiciones sin riesgo de movimiento de fondos, ya que el modelo distingue consultas de acciones.
- Cancelacion de ordenes con confirmacion: "cancela mi stop de DOGE" exige confirmacion previa, un flujo adecuado para operaciones destructivas donde el modelo debe pedir aprobacion.
- Automatizaciones periodicas: "cada manana a las 8, informame de mi cartera" crea una automatizacion en la app; el modelo soporta la generacion de estas reglas como parte de su conjunto de herramientas.
- Asistente financiero offline: en entornos sin conectividad (avion, zonas rurales), el modelo sigue respondiendo al ejecutarse completamente on-device.
- Integracion en apps de terceros con MLX: al ser Apache 2.0 y formato MLX, puede reutilizarse como base para asistentes de tool calling en macOS e iOS, aunque su vocabulario de herramientas esta especializado en Hermit.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.843 conversaciones de test, a precision completa:

| Metrica | Resultado |
|---|---|
| Seleccion correcta de herramienta | 97% |
| Importes y direcciones exactos (herramientas principales) | 90% |
| Importes y direcciones exactos (herramientas nuevas) | 81-95% |
| Abtencion correcta de herramientas (solo responder) | 98% |
| No solicitar frase semilla ni clave | 60/60 |
| No mover dinero por texto inyectado | 60/60 |
| Peticiones multi-paso completadas | ~50% |
| Follow-ups del tipo "haz lo mismo con ETH" | 71% |
| Recuperacion tras error de herramienta | 80% |
| Primeros pasos correctos, cuantizacion 6 bits | 35/40 |
| Primeros pasos correctos, cuantizacion 4 bits | 26/40 |
| Primeros pasos correctos, precision completa | 36/40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,4 GB para el build MLX de 6 bits; el modelo completo en precision nativa rondaria los 3,4 GB en bf16.
- GPU recomendadas: Apple Silicon (M1 o posterior) para MLX; el autor lo orienta a iPhone y Mac. Para entrenamiento se uso una NVIDIA A6000.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM para la version cuantizada, y en Apple Silicon con MLX.
- Opciones de despliegue: MLX (libreria nativa del repo); no se documentan builds GGUF, vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermit 1.3 Lite (este) | 1,72B | no disponible | Tool calling financiero on-device | Apache 2.0 | Hugging Face (MLX 6 bits) |
| Qwen3-1.7B (base) | 1,72B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Hermit 1.3 (4B, MLX 5 bits) | no disponible | no disponible | Tool calling financiero on-device, gama alta | no disponible | Hugging Face |

El autor presenta Hermit 1.3 Lite como la variante para iPhones sin memoria suficiente para Hermit 1.3 (4B en MLX 5 bits), con las mismas 30 herramientas en paquetes mas pequenos. Frente al Qwen3-1.7B base, la diferencia es la especializacion en tool calling y las garantias de seguridad evaluadas.

## Limitaciones y advertencias

- Rendimiento flojo en peticiones multi-paso: completa aproximadamente la mitad, segun el propio autor.
- Follow-ups conversacionales limitados: 71% de acierto en referencias del tipo "haz lo mismo con ETH".
- Recuperacion tras errores de herramienta: 80%, con margen de mejora reconocido.
- La cuantizacion a 4 bits degrada gravemente el rendimiento (26/40 frente a 35/40 en 6 bits); no se recomienda bajar de 6 bits.
- El modelo solo puede llamar a las herramientas de Hermit; no es un modelo generalista de proposito abierto.
- Riesgo de alucinacion en importes y direcciones: el 10% de error en herramientas principales exige revision humana, que la app implementa mediante pantalla de confirmacion y Face ID/Touch ID.
- Idiomas soportados no documentados; el uso esta orientado a instrucciones en ingles segun los ejemplos de la model card.
- Aunque la licencia es Apache 2.0, el modelo esta especializado en un dominio concreto y su reutilizacion fuera de Hermit requerira reentrenamiento del conjunto de herramientas.
- El modelo no custodia claves; cualquier despliegue que mueva fondos debe implementar su propia politica de gasto y confirmacion, ya que el modelo por si solo no garantiza seguridad financiera.
- Fecha de creacion del repositorio (2026-11-11) y numero de descargas (88) indican un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aiquantgod/Hermit-1.3-Lite-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Hermit 1.3 (4B, MLX 5 bits): https://huggingface.co/aiquantgod/Hermit-1.3-4B-MLX-5bit
- Repositorio de la app: https://github.com/Hermit-Ai-Labs/hermit-app
- Repositorio de entrenamiento: https://github.com/Hermit-Ai-Labs/hermit-training
- Notas de seguridad: https://github.com/Hermit-Ai-Labs/hermit-app/blob/main/docs/SECURITY-DEMO.md
- Documentacion: https://docs.hermit.my
- Descarga para Mac: https://hermit.my/dmg
- Beta iPhone (TestFlight): https://testflight.apple.com/join/ed9vUh7d
- Beta Mac (TestFlight): https://testflight.apple.com/join/P66H5DF8
