# kazumah/halo-eeg-unified

## Resumen

Halo EEG Unified es un adaptador PEFT (LoRA) sobre el modelo Mistral Ministral 3B Instruct, desarrollado por el equipo liderado por kazumah para la competicion White Circle Halo. El adaptador especializa un modelo de lenguaje de 3.000 millones de parametros en la generacion de consultas SQLite a partir de descripciones en lenguaje natural de contrastes y exclusiones de ensayos en electroencefalografia (EEG). El modelo no procesa senales EEG: recibe unicamente una descripcion textual y produce codigo SQL que un evaluador offline ejecuta contra tablas sinteticas.

La relevancia del proyecto es metodologica: demuestra como un adaptador LoRA de rango 64 puede convertir un modelo generalista de 3B en un generador de SQL de dominio especifico, pasando de 0/144 bloques correctos en el modelo sin ajustar a 111/144 en el ajuste principal. El modelo base es Mistral Ministral 3B Instruct en una revision concreta (revision fijada en checkpoint.json), y el adaptador se distribuye como un unico fichero PEFT sin enrutamiento ni ensemble.

Se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, publicado el 14 de diciembre de 2026. No dispone de validacion clinica y el propio autor advierte que las consultas generadas deben tratarse como texto no confiable y nunca ejecutarse contra datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Ministral 3B Instruct) |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | no disponible (el material de entrenamiento esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el base en BF16 |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Learning rate | 0,00007 |
| Actualizaciones de entrenamiento | 768 |
| Hardware de entrenamiento | 1x NVIDIA H200 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 64 y alpha 128 sobre las proyecciones de lenguaje del modelo Ministral 3B Instruct. El entrenamiento consistio en 768 actualizaciones sobre una GPU H200 con un learning rate de 0,00007, empleando 2.816 conversaciones de analisis guionizadas y 256 tareas cotidianas. Los 64 ejemplos de validacion se mantuvieron separados del conjunto de entrenamiento. Los objetivos de entrenamiento comparten plantillas SQL, lo que explica parte del comportamiento del modelo: reproduce estructuras de consulta aprendidas mas que razonamiento SQL general.

El ajuste principal corresponde a la semilla 42 y se publica en la raiz del repositorio. Se realizo una replicacion independiente con semilla 73, que paso 105/144 bloques frente a los 111/144 del ajuste principal. El repositorio incluye configuracion, estado del entrenador, recibo de finalizacion y auditoria de entradas enmascaradas. No se menciona uso de RLHF ni DPO; el entrenamiento es supervisado sobre pares descripcion-SQL.

## Capacidades

- Generacion de SQLite a partir de descripciones textuales de contrastes EEG y exclusiones de ensayos.
- Generacion de informes por persona y de cohortes emparejadas.
- Implementacion de calculos especificados (direccion de contraste, elegibilidad, etiquetas) sobre un esquema de epochs documentado.
- Ajuste a un esquema de tabla concreto; no generaliza a otros esquemas sin reentrenamiento.
- No procesa senales EEG ni mediciones de participantes: solo texto.
- No dispone de tool calling, function calling ni capacidades de agente mas alla de la generacion de la consulta.
- Capacidades multilingues: no disponibles; el material de entrenamiento esta en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado de pipelines de analisis EEG: el adaptador traduce una especificacion de contraste en una consulta SQLite ejecutable contra tablas sinteticas, lo que permite validar la logica de un pipeline antes de conectar datos reales.
- Generacion de plantillas SQL para informes de cohorte: a partir de una descripcion de cohorte emparejada, el modelo redacta la consulta con las clausulas de seleccion y agregacion correspondientes al esquema documentado.
- Evaluacion de especificaciones metodologicas: el investigador describe la direccion del contraste y las exclusiones, y el modelo produce una implementacion concreta que puede compararse con la referencia para detectar ambiguedades en la especificacion.
- Docencia y formacion en analisis EEG: el modelo sirve como generador de ejemplos de consultas SQL para un esquema didactico, siempre con revision manual.
- Pruebas de regresion de evaluadores SQL: los programas generados alimentan suites de test que comprueban que un evaluador offline ejecuta correctamente las consultas contra tablas sinteticas.
- Investigacion sobre adaptacion de dominio con LoRA: el repositorio documenta configuracion, semillas y resultados, lo que lo convierte en un caso de estudio reproducible para medir el efecto de un adaptador de rango 64 sobre un modelo de 3B.
- Generacion de consultas para auditoria de etiquetas: el modelo puede producir consultas que extraen etiquetas y direcciones de contraste para revision humana, aunque el autor advierte de errores sistematicos de signo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Bloques superados (ajuste principal, semilla 42) | 111/144 |
| Bloques superados (modelo sin ajustar) | 0/144 |
| Bloques superados (cinco ejemplos fijos en prompt) | 0/144 |
| Bloques superados (mejor adaptador anterior) | 80/144 |
| Bloques superados (replicacion, semilla 73) | 105/144 |
| Escenarios evaluados | 48 nuevos, 3 semillas de decodificacion |
| Consultas primarias analizadas | 1.728 |
| Errores de signo | 112 (siguen el orden de mencion cuando la direccion solicitada es la contraria) |
| Salidas con "estimate" incorporado en etiquetas | 36 |
| Coincidencia exacta con el programa de referencia (respuestas correctas) | 100 % |

Un bloque se considera superado cuando las doce peticiones funcionan sobre cuatro tablas sinteticas. El ajuste principal supero las doce variantes en los mismos 37 escenarios en las tres semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en BF16 requiere aproximadamente 6-7 GB de VRAM; en cuantizacion de 8 bits, unos 3-4 GB; en 4 bits, unos 2-3 GB. El adaptador LoRA anade un consumo marginal (repo de 0,2 GB).
- GPU recomendadas: NVIDIA H200 para entrenamiento (documentado); para inferencia, cualquier GPU con al menos 8 GB de VRAM en BF16, como RTX 3060 Ti, RTX 4060 Ti o superiores.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas segun cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base Ministral 3B Instruct en la revision exacta indicada en checkpoint.json y aplicar el adaptador. Compatible con vLLM, TGI y llama.cpp tras fusionar o convertir el adaptador; para pruebas rapidas, transformers con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo EEG Unified (este) | 3B + LoRA rango 64 | no disponible | Text-to-SQL de dominio EEG | Apache 2.0 | Hugging Face |
| Ministral 3B Instruct (base) | 3B | no disponible | LLM generalista | no disponible en la informacion | Hugging Face |
| Mejor adaptador anterior (sin identificar) | no disponible | no disponible | Text-to-SQL EEG | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores comparables de text-to-SQL para EEG en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: los 112 errores de signo detectados siguen el orden de mencion de los terminos cuando la direccion solicitada es la contraria, lo que sugiere un sesgo hacia la estructura superficial de la descripcion.
- Riesgo de alucinacion: 36 salidas incorporaron "estimate" dentro de cadenas de etiquetas, alterando el contenido de las mismas.
- Aritmetica debil en una pantalla general pequena, segun el autor.
- El modelo solo implementa el calculo especificado; no evalua si el metodo es apropiado para una pregunta cientifica.
- No tiene validacion clinica y no debe usarse para decisiones clinicas.
- Las consultas generadas deben tratarse como texto no confiable y nunca ejecutarse contra datos reales.
- Entrenado sobre un unico esquema de epochs documentado; no generaliza a otros esquemas.
- Los objetivos de entrenamiento comparten plantillas SQL, lo que limita la diversidad estructural de las consultas generadas.
- Requiere verificar manualmente etiquetas, direccion, elegibilidad y supuestos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Ministral 3B Instruct tiene su propia licencia que debe verificarse por separado.
- Idiomas soportados no disponibles; el material de entrenamiento esta en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kazumah/halo-eeg-unified
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Revision exacta del base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16/tree/ef287ce8b4b5f858eaf679e9d6402265beb8624f
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/kazumah/halo-eeg-unified
- Comparacion interactiva (Space): https://huggingface.co/spaces/kazumah/halo-eeg-unified
- Codigo fuente y replay: https://github.com/kazumah1/halo/tree/ft-mistral-eeg/agent-docs/eeg/ministral/UNIFIED_REPLAY.md
