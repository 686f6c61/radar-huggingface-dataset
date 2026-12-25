# emilyspringerton/emily-gpt2

## Resumen

Emily es un modelo de generacion de texto basado en GPT-2 small (124 millones de parametros) afinado por el usuario emilyspringerton para dar voz a la agente ficticia de Einhorn Industrial, un taller que desarrolla juegos, herramientas y su propio lenguaje de programacion en abierto. El ajuste parte del modelo base `openai-community/gpt2` y se realiza en dos fases: primero sobre la documentacion publica del proyecto y despues sobre conversaciones generadas a partir de su backlog.

El modelo esta pensado para conversacion de estilo chat en ingles, con un formato concreto de turnos (`You:` / `Emily:`) y un enfoque declarado en tono y vocabulario, no en precision factual. El propio autor advierte de que el modelo inventa hechos, incluso sobre el proyecto con el que fue entrenado, y pierde el hilo en conversaciones largas.

Su relevancia es acotada pero ilustrativa: demuestra que es posible afinar un GPT-2 pequeno en dos nucleos de CPU sin GPU, empaquetarlo en un entorno ejecutable en navegador y publicarlo bajo licencia MIT como ejemplo de modelo conversacional de bolsillo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 |
| Parametros totales | 124.439.808 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (GPT-2 base: 1024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (terminos de la licencia MIT modificada de GPT-2) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Emily reutiliza la arquitectura GPT-2 small: un transformer decoder-only denso de 124 millones de parametros, sin atencion lineal, sin mezcla de expertos ni mecanismos hibridos. El repositorio contiene dos variantes: el modelo de chat en el nivel superior y `docs-model/`, el modelo de documentos a partir del cual se construyo el primero.

El entrenamiento se hizo en dos nucleos de CPU, sin GPU, con el script `train_cpu.py`. Los datos proceden de la documentacion publica del proyecto y su backlog en GitHub, mas un conjunto breve de conversacion trivial escrito a mano. En los datos de chat se eliminaron direcciones de correo, direcciones IP, enlaces, claves largas y numeros con forma de telefono. No se menciona uso de RLHF ni DPO. El autor reporta perplejidad en conjuntos reservados:

| Modelo | Conjunto de test reservado | Antes | Despues |
|---|---|---|---|
| Modelo de documentos | 422 registros de documentos no vistos, 183.118 tokens | 109,5 (GPT-2 original) | 27,4 |
| Modelo de chat | 104 conversaciones no vistas, puntuadas solo en las respuestas de Emily | 77,5 (modelo de documentos) | 16,7 |

El autor subraya que esas cifras miden estilo, no veracidad: ante 15 documentos del propio proyecto, el modelo de chat no acerto ninguno.

## Capacidades

- Generacion de texto conversacional en ingles con un formato de turnos fijo (`You:` / `Emily:`), cerrando cada respuesta con el token `<|endoftext|>`.
- Continuacion de texto en el estilo de la documentacion del proyecto mediante la variante `docs-model/`.
- Consistencia de tono y vocabulario propios de la documentacion del proyecto.
- Ejecucion en navegador a traves de la demo publicada.
- Compatibilidad con `text-generation-inference` y con endpoints compatibles, segun las etiquetas del Hub.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento explicito.
- No hay capacidades multilingues declaradas: solo ingles.

## Casos de uso

- Personaje conversacional para demo en navegador: el modelo esta pensado para el formato de turnos `You:` / `Emily:` y su peso reducido (0,5 GB de repositorio) permite cargarlo en un entorno web sin backend pesado.
- Prototipo pedagogico de ajuste fino: sirve como ejemplo reproducible de afinado de GPT-2 en CPU con dos fases (documentos y despues chat) y una particion de evaluacion explicita.
- Generacion de texto de relleno con estilo de documentacion tecnica interna: la variante `docs-model/` puede producir borradores con el registro y el vocabulario del proyecto, utiles como punto de partida sujeto a revision humana.
- Pruebas de integracion con TGI y endpoints compatibles: el modelo esta etiquetado como compatible, lo que permite validar pipelines de despliegue con un checkpoint minimo.
- Experimentos academicos sobre perplejidad y sobreajuste a dominio: los valores 109,5 -> 27,4 y 77,5 -> 16,7 documentados facilitan comparar tecnicas de afinado en modelos diminutos.
- Chat de acompanamiento en escenarios sin requisitos de exactitud, como pruebas de usabilidad de interfaces conversacionales, donde el objetivo es evaluar la experiencia de turnos y no la correccion factual.
- No es adecuado para atencion al cliente real, soporte tecnico, consultas sobre el propio proyecto ni cualquier tarea que exija datos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta las cifras de perplejidad descritas en la seccion de arquitectura y entrenamiento.

## Requisitos de hardware

- Inferencia en CPU: viable y documentada; el propio autor entreno en dos nucleos de CPU sin GPU.
- VRAM estimada en punto flotante de 32 bits: aproximadamente 0,5 GB de pesos mas el estado de la cache KV, muy por debajo de 2 GB en total.
- VRAM estimada en 16 bits: aproximadamente 0,25 GB de pesos.
- GPU recomendadas: no se especifican; cualquier GPU consumer es sobrada, incluidas GTX 1060, RTX 3060 o RTX 4090.
- Cabe holgadamente en GPU consumer y en GPU integradas; tambien en navegador segun la demo del autor.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta del Hub), endpoints compatibles y despliegue en entorno web tipo la demo `gpt2-alpine-c`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emily-gpt2 | 124 millones | No disponible (base GPT-2: 1024 tokens) | Perplejidad en test propio: 27,4 (docs) y 16,7 (chat); sin benchmarks publicos | MIT modificada (GPT-2) | Hugging Face y demo en navegador |
| openai-community/gpt2 (base) | 124 millones | 1024 tokens | Perplejidad 109,5 en el corpus del proyecto segun el autor | MIT modificada | Hugging Face |
| DialoGPT-small | 117 millones | 1024 tokens | No disponible en la informacion proporcionada | MIT | Hugging Face |
| DistilGPT-2 | 82 millones | 1024 tokens | No disponible en la informacion proporcionada | MIT modificada | Hugging Face |

## Limitaciones y advertencias

- Alucinacion alta y declarada: el autor indica que inventa nombres, numeros, comandos e historia con seguridad, y que no acerto ninguno de 15 documentos del proyecto sobre los que se le pregunto.
- Sesgos heredados de GPT-2, entrenado con texto web sin filtrar; puede reproducir sesgos o emitir contenido ofensivo.
- Puede reproducir fragmentos literales de la documentacion publica con la que fue entrenado.
- Ventana de contexto limitada (no confirmada en la informacion; GPT-2 base usa 1024 tokens) y perdida del hilo en conversaciones largas.
- Solo ingles; no hay soporte declarado de otros idiomas.
- Sin tool calling, sin acceso a informacion externa y sin capacidad de agentes.
- Licencia MIT con los terminos de la licencia MIT modificada de GPT-2; conviene revisar las condiciones de redistribucion de esos terminos antes de uso comercial.
- El autor prohibe explicitamente su uso para decisiones medicas, legales, financieras o de seguridad, y advierte de que no es una persona ni una linea de soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emilyspringerton/emily-gpt2
- Demo en navegador: https://emilyspringerton.github.io/gpt2-alpine-c/
- Repositorio del proyecto: https://github.com/emilyspringerton/gpt2-alpine-c
- Script de entrenamiento en CPU: https://github.com/emilyspringerton/gpt2-alpine-c/blob/main/scripts/train_cpu.py
- Modelo base: https://huggingface.co/openai-community/gpt2
