# AIHeikki/mishra-desktop-2

## Resumen

Mishra-Desktop-2 es un prototipo de investigación de pesos abiertos publicado por AIHeikki que explora cuánta capacidad neuronal requiere realmente el bucle mecánico de la interacción con un ordenador. Se compone de cuatro checkpoints compactos en FP16 que suman 18.967.867 parámetros activos (36,19 MiB en disco) y cooperan mediante enrutado condicional sobre NVIDIA Open Computer Agent (NOCA v0.0.1) y descubrimiento de herramientas MCP en modo solo lectura.

El modelo está pensado para ejecutarse íntegramente en local, sobre Apple Silicon vía MLX o en CPU con NumPy puro, sin conexión a internet y con coste cero de GPU en la nube. Su función principal es rellenar formularios estructurados de práctica (recepciones de mercancía, visitas de estudio, oportunidades de venta) a partir de notas breves en inglés de hasta 127 tokens, con desplazamientos exactos de citas, y aprender formularios personalizados de 3 a 6 líneas a partir de un único par de ejemplo.

Es relevante ahora porque demuestra empíricamente que la diversidad de datos de entrenamiento puede superar al escalado de parámetros en esta clase de tareas: un lector de 1,70M con ejemplos variados iguala o supera a uno de 10,64M entrenado con los mismos ejemplos. Además, el enrutado condicional redujo las llamadas al lector de 10,64M en un 78 % (de 232 a 51) sobre 94 tareas de regresión conocidas, con resultados de borrador idénticos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer diminuto (tiny-transformer), familia mishra-class, con enrutado condicional multi-modelo |
| Parametros totales | 18.967.867 activos en 4 checkpoints (4.941.571 + 10.635.240 + 1.695.528 + 1.695.528) |
| Parametros activos | No es MoE; los 18.967.867 parámetros son activos según el autor |
| Longitud de contexto | No disponible (las notas de entrada se limitan a ≤127 tokens) |
| Tipos de cuantizacion | FP16 (checkpoints en safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (notas breves en inglés; no se declaran otros idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); también ejecutable en NumPy CPU |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro checkpoints FP16 especializados que se enrutan según la ruta de NOCA: `noca/planning` (política de acción, 4.941.571 parámetros, 9,43 MiB), `noca/reading` (lector de 10,64M, 20,29 MiB), `noca/general` (redacción variada, 1.695.528 parámetros, 3,24 MiB) y `noca/letters` (notas más largas, 1.695.528 parámetros, 3,24 MiB). Existe además un comparador inactivo `small` de 1.695.528 parámetros. Todos los lectores se entrenaron desde inicialización aleatoria en un Apple M3 con MLX y 24 GiB de memoria unificada, sin GPU en la nube.

La innovación técnica destacable es el enrutado condicional: en lugar de invocar siempre al lector grande, el sistema decide qué checkpoint usar según la tarea, lo que redujo las llamadas al lector de 10,64M en un 78 % (232 a 51) sobre 94 tareas de regresión con resultados idénticos. El hallazgo principal del autor es que la diversidad de entrenamiento superó al escalado de parámetros: el lector de 1,70M entrenado con ejemplos variados obtuvo 13/24 exactos en desarrollo y 6/12 en reservado, frente a 14/24 y 6/12 del lector de 10,64M entrenado con los mismos ejemplos. No se documentan datos de RLHF ni DPO.

## Capacidades

- Relleno de formularios estructurados de práctica (recepciones de mercancía, visitas de estudio, oportunidades de venta) a partir de notas en inglés de hasta 127 tokens.
- Extracción de citas con desplazamientos exactos sobre el texto de entrada.
- Aprendizaje en un solo disparo de formularios personalizados de 3 a 6 líneas mediante `mishra_teach_preview`.
- Enrutado condicional entre cuatro checkpoints especializados según la ruta de NOCA (`planning`, `reading`, `general`, `letters`).
- Descubrimiento de herramientas MCP en modo solo lectura; `mishra-preview` y `mishra-audit` superan `noca mcp check` junto a brokers deterministas externos (9 herramientas en la prueba unificada).
- Modo de fallo seguro: devuelve `REVIEW` ante incertidumbre en lugar de adivinar.
- Ejecución 100 % local en Apple Silicon (MLX) o CPU NumPy, sin conexión a internet.
- No soporta visión, audio, tool calling general ni razonamiento multi-paso fuera de su bucle de práctica.

## Casos de uso

- Recepción de mercancía en un flujo controlado: el modelo rellena formularios de goods receipts a partir de notas breves en inglés, con desplazamientos de cita exactos que permiten auditar cada campo contra el texto original.
- Registro de visitas de estudio: convierte notas de una visita en un formulario estructurado de 3 a 6 líneas, aprendido a partir de un único par de ejemplo mediante `mishra_teach_preview`.
- Cualificación de oportunidades de venta: extrae campos de una nota comercial y marca `REVIEW` cuando la redacción se sale de los estilos practicados, dejando la decisión a un modelo mayor o a un humano.
- Enrutado de agentes de escritorio: integrado en NOCA v0.0.1, decide qué checkpoint atiende cada tarea y reduce un 78 % las llamadas al lector grande en 94 tareas de regresión.
- Descubrimiento de herramientas MCP: `mishra-preview` y `mishra-audit` validan herramientas MCP en solo lectura con `noca mcp check`, útil para inventariar brokers deterministas antes de conceder permisos de escritura.
- Escalado selectivo a un modelo de 4B: sobre 31 sondas OOD, la combinación con escalado selectivo a un modelo de 4B alcanzó 30/31 exactas o en bloque, con 19,2 ms de latencia media en CPU.
- Prototipado de investigación sobre eficiencia: sirve como banco de pruebas reproducible (bundle de replay de 37,23 MiB) para estudiar diversidad de datos frente a escalado de parámetros en transformers diminutos.

## Benchmarks y rendimiento

| Reader | Tiempo de entrenamiento en M3 | Dev exacto / 24 | Reservado exacto / 12 | Borradores erróneos / 18 reservados |
|---|---:|---:|---:|---:|
| `1.70M` baseline (`small`) | 28,91 s | 13/24 | 6/12 | 1 |
| `10.64M` mismos ejemplos (`large`) | 147,39 s | 14/24 | 6/12 | 1 |
| `1.70M` variado (diversidad) | No disponible | No disponible | No disponible | No disponible |

Otros resultados publicados por el autor:

- Enrutado condicional: reducción del 78 % en llamadas al lector de 10,64M (232 → 51) sobre 94 tareas de regresión, con resultados de borrador idénticos.
- Sondas OOD nuevas: 0/33 borradores erróneos, 19,2 ms de latencia media en CPU, 28/33 devolvieron `REVIEW`.
- Con escalado selectivo a un modelo de 4B: 30/31 exactas o en bloque.
- Verificación de replay: `replay.py` en 31,21 s en CPU NumPy sin Chrome, NOCA ni internet; `check_preview.py --noca` en 2,65 s.

## Requisitos de hardware

- VRAM estimada: 36,19 MiB de pesos FP16 en disco; la huella en memoria es mínima y cabe en cualquier equipo.
- GPU recomendadas: no requiere GPU; el autor lo ejecuta en Apple M3 con 24 GiB de memoria unificada vía MLX y en CPU con NumPy puro.
- Cabe en cualquier GPU de consumo y en CPU sin aceleración; no se documentan requisitos de VRAM específicos.
- Opciones de despliegue: MLX (Apple Silicon), NumPy CPU, y el bundle de replay `Mishra-Desktop-NOCA-replay.zip`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 19,2 ms de media en CPU sobre las sondas OOD; el replay completo tarda 31,21 s y `check_preview.py --noca` 2,65 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Mishra-Desktop-2 | 18,97M activos (4 checkpoints) | ≤127 tokens de nota | Apache-2.0 | Hugging Face, MLX/NumPy | Agente de escritorio de práctica con NOCA y MCP |
| mishra-chess-5m | No disponible | No disponible | Apache-2.0 | Hugging Face | Especialista de la misma familia mishra-class |
| mishra-grid-5m | No disponible | No disponible | Apache-2.0 | Hugging Face | Especialista de la misma familia mishra-class |
| mishra-rescue-5m | No disponible | No disponible | Apache-2.0 | Hugging Face | Especialista de la misma familia mishra-class |

No se dispone de comparativas con modelos de propósito general de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- No es un trabajador de escritorio general ni empresarial: solo opera dentro de ventanas de práctica de Chrome controladas y vistas previas en solo lectura; no maneja SAP, Salesforce, Odoo en vivo, Slack, correo ni ajustes del sistema, y no realiza escrituras externas reales.
- Comprensión lingüística abierta muy limitada: fuera de los estilos de redacción practicados devuelve `REVIEW` de forma conservadora (28/33 sondas OOD).
- No incluye binarios de NVIDIA ni aislamiento del sistema operativo: la CLI de NOCA, los sandboxes OpenShell y las máquinas virtuales objetivo no están en el repositorio.
- No sustituye reglas de negocio deterministas: en pruebas emparejadas tempranas, los tres lectores independientes cometieron los mismos errores correlacionados con confianza >0,99 (trataron un depósito como presupuesto y a un vendedor como cliente); las comprobaciones de roles, límites contractuales y verificación independiente siguen siendo obligatorias.
- No se declara precisión general de escritorio ni ahorro energético medido; la reducción del 78 % es una comparación de regresión sobre 94 tareas previamente estudiadas.
- Licencia Apache-2.0: permite uso comercial, pero el alcance funcional real del modelo es el de un prototipo de investigación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado ni idiomas declarados en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIHeikki/mishra-desktop-2
- mishra-chess-5m: https://huggingface.co/AIHeikki/mishra-chess-5m
- mishra-grid-5m: https://huggingface.co/AIHeikki/mishra-grid-5m
- mishra-rescue-5m: https://huggingface.co/AIHeikki/mishra-rescue-5m
- Brief de investigación (referenciado en la model card): `mishra_desktop/gen2/output/pdf/Mishra-Desktop-NOCA-brief.pdf`
- Bundle de replay (referenciado en la model card): `Mishra-Desktop-NOCA-replay.zip`
