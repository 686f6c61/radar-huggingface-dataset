# Hetavin/Viper-NLU

## Resumen

Viper-NLU es un sistema de comprensión del lenguaje natural (NLU) orientado a la conversión de comandos de ordenador en planes JSON ejecutables. Lo desarrolla Hetavin (Hetavin Pokiya) y se distribuye como un modelo quantizado a 8 bits en formato ONNX, con un tamaño aproximado de 34 MB, lo que permite ejecutarlo en CPU de forma completamente offline. El modelo está entrenado a partir de `sentence-transformers/all-MiniLM-L6-v2` y se presenta en versión 0.1.0 Beta.

El problema que resuelve es el de traducir instrucciones en lenguaje natural (inglés o hinglish, es decir, hindi escrito en alfabeto latino) a una representación estructurada de pasos con herramientas y argumentos, sin ejecutar ninguna acción por sí mismo: el programa anfitrión decide y ejecuta. La salida incluye un campo `status` que puede ser `ready` (plan listo) o `ask` (el modelo requiere una aclaración antes de continuar), y los pasos pueden declarar dependencias entre sí (`depends_on`).

Es relevante ahora porque propone un enfoque de asistente de escritorio ligero y determinista en cuanto a formato (JSON con esquema fijo) que funciona sin GPU ni conexión a red, con 50 herramientas predefinidas que cubren aplicaciones, archivos, volumen, música, alarmas, Wi-Fi, teclado y ratón, reinicio y apagado. El contexto máximo no está documentado; el modelo base MiniLM-L6 tiene una longitud máxima de 512 tokens, pero la model card no lo especifica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en transformer (derivada de sentence-transformers/all-MiniLM-L6-v2); dos componentes ONNX: `reader.onnx` y `writer.onnx` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base MiniLM-L6 admite hasta 512 tokens) |
| Tipos de cuantización | 8 bits (ambos componentes ONNX están cuantizados a 8 bits) |
| Idiomas soportados | en, hi (hindi en alfabeto latino, hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`reader.onnx`, `writer.onnx`), más `tokenizer.json`, `pieces.json` y `settings.json` |
| Tamaño del repositorio | 0.0 GB según HF (model card indica 34 MB) |
| Librería | onnx |
| Versión | 0.1.0 Beta |
| Requisitos de entorno | Python 3.10 a 3.14; no carga con `transformers` ni `pipeline()` |

## Arquitectura y entrenamiento

La arquitectura se apoya en `sentence-transformers/all-MiniLM-L6-v2`, un transformer encoder derivado de MiniLM-L6-H384-uncased (Microsoft, licencia MIT; `all-MiniLM-L6-v2` bajo Apache 2.0). Sobre esa base, el autor entrena dos componentes separados: un `reader` que interpreta el comando (ajustado adicionalmente desde all-MiniLM-L6-v2 y cuantizado a 8 bits) y un `writer` que genera el plan JSON (también a 8 bits). La salida se estructura en pasos con `id`, `tool`, `args` y, cuando corresponde, `depends_on`, además de un `status` que puede ser `ready` o `ask` con una `question` de aclaración.

No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Se sabe que parte de las frases de entrenamiento provienen de los conjuntos públicos HWU64 (CC BY 4.0) y CLINC150 (CC BY 3.0), adaptados y con nuevas respuestas asignadas. El modelo soporta 50 herramientas predefinidas accesibles mediante `CommandModel().tools`. La API expone `predict()` y un patrón de preguntas y respuestas (`question` y `answer`) para completar comandos ambiguos. El modelo no ejecuta acciones: devuelve el plan y una señal `ask_first` para que el programa decida cómo proceder.

## Capacidades

- Generación de planes JSON a partir de comandos en inglés y hinglish, con esquema fijo de pasos y herramientas.
- Clasificación de intención y relleno de slots (slot filling) implícita en la generación del plan.
- Gestión de comandos múltiples con dependencias (`depends_on`), como en el ejemplo de apagar el Wi-Fi y después reproducir música.
- Petición de aclaración cuando falta información (`status: "ask"` con campo `question`).
- Señal de seguridad `ask_first` para indicar al programa que debe confirmar con el usuario antes de ejecutar.
- Cobertura de 50 herramientas: apertura y cierre de aplicaciones, operaciones de archivos (buscar, copiar, mover, borrar), volumen, brillo, música, capturas de pantalla, alarmas, temporizadores, recordatorios, notas, ajustes de Wi-Fi y otros, clics y pulsaciones de teclas, reinicio y apagado.
- Ejecución offline en CPU, sin red ni GPU.
- No soporta chat general, tareas de internet, correo electrónico ni voz.

## Casos de uso

- Asistente de escritorio local para lanzar aplicaciones y configurar el sistema: el modelo traduce "open Firefox" o "wifi off karo aur gaana chalao" a un plan JSON que el programa anfitrión ejecuta paso a paso, verificando `ask_first` antes de actuar.
- Automatización de tareas de archivos con confirmación: comandos de buscar, copiar, mover o borrar se convierten en pasos con la herramienta `file.*` y argumentos; el programa puede exigir confirmación en acciones irreversibles configurando la política a partir de `ask_first`.
- Control por voz o texto en sistemas con recursos limitados: al ser un modelo de 34 MB cuantizado a 8 bits y ejecutable en CPU, puede integrarse en dispositivos sin GPU o entornos sin conexión.
- Diálogo de aclaración en asistentes de productividad: ante comandos incompletos como "set an alarm", el modelo devuelve `status: "ask"` con la pregunta y admite una segunda llamada con `question` y `answer` para completar el plan (por ejemplo, "7 am").
- Soporte multilingüe para usuarios de hindi e inglés (hinglish): comandos mezclados en hinglish se resuelven con el mismo esquema JSON, útil en productos dirigidos a usuarios del subcontinente indio.
- Enrutamiento de intenciones en pipelines de automatización personal: el JSON resultante puede consumirse como especificación de tareas en un orquestador local, evitando que el LLM tenga acceso directo a las herramientas.
- Control de ajustes del sistema (Wi-Fi, volumen, brillo, energía): el modelo genera pasos de `setting.set` o `power.*` que el anfitrión puede auditar contra una lista blanca de herramientas.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre conjuntos generados por el mismo equipo (principalmente con ayuda de IA y a partir de patrones). "Right" significa que todo el JSON es correcto; "Wrong plan" indica que hay pasos pero con una herramienta o valor incorrecto, contado antes de que el modelo avise.

| Prueba | Comandos | Right | Wrong plan |
|---|---|---|---|
| Parte de comprobación, similar a los comandos de entrenamiento | 11.904 | 90,3 % | 7,4 % |
| Patrones de frase nuevos | 1.281 | 92,5 % | 4,9 % |
| Comandos peligrosos | 300 | 85,7 % | 10,3 % |
| Fuera de dominio (correos, web, etc.) | 300 | 88,7 % | 6,0 % |
| Comandos poco claros | 200 | 67,0 % | 17,5 % |
| Archivos y carpetas | 200 | 75,5 % | 16,0 % |
| Comandos para Windows, Mac y Linux | 200 | 87,5 % | 9,5 % |

En la parte de comprobación, `ask_first` avisó en 699 de los 846 planes incorrectos; los otros 147 (12 de cada 1.000 comandos) fueron incorrectos sin aviso.

No se publican resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- Tamaño del modelo: aproximadamente 34 MB en disco según la model card; el repositorio en Hugging Face figura con 0.0 GB.
- VRAM: no aplica en uso habitual; el modelo está pensado para ejecutarse en CPU. No se documenta el consumo de memoria en RAM.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en cualquier equipo de consumo: sí, al ser un modelo de 34 MB cuantizado a 8 bits; no se documentan requisitos mínimos de CPU ni de memoria RAM.
- Opciones de despliegue: paquete Python `Viper-Nlu` (instalación con `pip install Viper-Nlu`), que incluye el modelo y la API `CommandModel`. No es compatible con `transformers` ni con `pipeline()`; no se documenta soporte directo mediante vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Plataformas probadas: Windows 11; no probado en macOS ni Linux (aunque existen pruebas de comandos para las tres plataformas).
- Requisito de Python: 3.10 a 3.14.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni el autor ni la model card ofrecen comparativas con alternativas). Se indica "no disponible" para los campos de comparación.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viper-NLU (este modelo) | no disponible (34 MB, 8 bits) | no disponible | Ver tabla de evaluación propia arriba | Apache 2.0 | Hugging Face y pip (`Viper-Nlu`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte que el modelo comete errores: hay que revisar siempre `ask_first` y no ejecutar pasos que no estén en una lista propia del anfitrión.
- Los datos de evaluación proceden de pruebas escritas por el mismo equipo, en su mayoría con ayuda de IA y a partir de patrones; la parte de comprobación se usó además para seleccionar el mejor entrenamiento. El modelo no se ha probado con usuarios reales, por lo que cabe esperar resultados inferiores en producción.
- Solo soporta inglés y hinglish. Otros idiomas pueden producir planes incorrectos incluso sin aviso.
- No es un modelo de chat: no hace tareas de internet, correo electrónico ni voz.
- Riesgo de planes incorrectos sin aviso: en la parte de comprobación, 147 de 846 planes incorrectos (12 de cada 1.000 comandos) no fueron advertidos por `ask_first`.
- Los comandos peligrosos obtienen un 85,7 % de acierto con un 10,3 % de planes incorrectos; conviene exigir confirmación explícita para acciones irreversibles como borrar o reiniciar.
- Solo se ha probado en Windows 11; no hay pruebas en macOS ni Linux, pese a que se evalúan comandos para las tres plataformas.
- No se documentan sesgos conocidos ni comportamiento de alucinación en lenguaje natural más allá del formato JSON.
- Dependencia de un paquete Python específico (`Viper-Nlu`) con Python 3.10–3.14; no funciona con `transformers` ni `pipeline()`.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; el `NOTICE` y la carpeta `licences` incluyen los textos de las licencias de las fuentes (all-MiniLM-L6-v2 Apache 2.0, MiniLM MIT, HWU64 CC BY 4.0, CLINC150 CC BY 3.0).
- Copyright 2026 Hetavin Pokiya.

## Enlaces

- Hugging Face: https://huggingface.co/Hetavin/Viper-NLU
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- MiniLM (fuente del modelo base): https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- HWU64 (datos de entrenamiento): https://github.com/xliuhw/NLU-Evaluation-Data
- CLINC150 (datos de entrenamiento): https://github.com/clinc/oos-eval
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios ni demos.
