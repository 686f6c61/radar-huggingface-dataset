# ambitionmagician/drbrentallenjensen-battery-energy-storage

## Resumen

Battery Energy Storage Specialist es un modelo especializado en almacenamiento de energia en baterias, derivado de SmolLM3-3B-Base mediante la fusion de un adaptador de dominio y su posterior cuantizacion a GGUF. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-battery-energy-storage` en Hugging Face. Su proposito es responder en lenguaje natural a consultas sobre quimica de iones de litio, arquitectura de celdas, gestion de packs, curvas de carga-descarga y estado de carga y salud.

El modelo tiene 3.075.098.624 parametros y se distribuye en formato GGUF Q4_K_M con un tamano de repositorio de 1,9 GB, pensado para ejecutarse en local con llama.cpp u Ollama sin conexion a internet. Es un modelo de texto en ingles, con licencia Apache-2.0, orientado a uso educativo y como ayuda de estudio, no a instalacion o mantenimiento real de sistemas de baterias.

Su relevancia es limitada pero concreta: ocupa un nicho muy especifico (documentacion tecnica de baterias) dentro de un modelo de 3B, con una validacion cuantificada en un examen propio de 160 preguntas donde la F1 media por conjunto de tokens sube de 0,2074 en el modelo base a 0,3205 en el ajustado (delta +0,1131).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de SmolLM3-3B-Base (detalles internos de capas y atencion no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Base de Hugging Face TB y anade un adaptador especializado en almacenamiento de energia en baterias, que se fusiona con el modelo base antes de cuantizar a GGUF Q4_K_M. No se detalla en la informacion disponible la configuracion interna del transformer (numero de capas, cabezas de atencion, tipo de atencion o ventana de contexto) ni si SmolLM3 incorpora alguna innovacion concreta como atencion hibrida o ventana deslizante.

El entrenamiento se realizo sobre 6.000 pares de preguntas y respuestas de entrenamiento mas 320 pares de validacion, durante 750 pasos, con un tema por modelo. Los datos son QA sinteticos variados, no ejercicios con plantilla fija. El autor reporta una evaluacion sellada sobre un examen propio de 160 preguntas de almacenamiento de energia en baterias: F1 de 0,2074 en el base frente a 0,3205 en el ajustado (delta +0,1131 de F1 media por conjunto de tokens, con umbral de mejora >= +0,05) y un Jaccard de 4-gramas de prompt maximo de 0,12, sin fugas literales (0/0). No consta uso de RLHF ni DPO. El propio autor advierte que el delta demuestra aprendizaje sobre esa distribucion sintetica, no dominio real de la materia.

## Capacidades

- Generacion de texto en ingles sobre almacenamiento de energia en baterias: quimica de iones de litio, arquitectura de celdas, gestion de packs.
- Explicacion de conceptos como estado de carga (SoC) frente a estado de salud (SoH), profundidad de descarga, C-rate, capacidad utilizable y eficiencia de ida y vuelta.
- Ejercicios guiados y cuestionarios de repaso para preparacion de examenes.
- Generacion de preguntas orientadas a consultar con un instalador o ingeniero cualificado.
- Ejecucion completamente offline en local, sin cuentas ni servicios en la nube.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Ayuda de estudio para cursos de quimica o ingenieria de baterias: el modelo explica conceptos en lenguaje llano (SoC frente a SoH, profundidad de descarga) y plantea preguntas de repaso antes de un examen, de forma totalmente offline.
- Estimacion guiada de capacidad utilizable: a partir de la capacidad nominal en kWh y la profundidad de descarga, el modelo puede acompanar el calculo paso a paso en una conversacion de texto.
- Comparacion conceptual de quimicas para un caso de uso: el modelo discute ventajas y desventajas de distintas quimicas de litio-ion como companero de estudio, no como fuente certificada.
- Preparacion de preguntas para profesionales: genera una lista de preguntas que el usuario puede llevar a un instalador o ingeniero cualificado sobre un sistema de almacenamiento.
- Apoyo en campo o en avion: al ejecutarse con Ollama o llama.cpp y ocupar 1,9 GB, funciona donde no hay cobertura de red.
- Generacion de documentacion formativa: redaccion de resumenes y notas de estudio sobre gestion de baterias y sistemas de almacenamiento en red, siempre como borrador a revisar.
- Consultas sobre protecciones que gestiona un BMS: ayuda a entender que protege un sistema de gestion de baterias (sobretension, subtension, temperatura, corriente), con la cautela de que no sustituye a documentacion de fabricante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de evaluacion proporcionado es el examen propio del autor (160 preguntas de almacenamiento de energia en baterias, F1 media por conjunto de tokens):

| Modelo | F1 (examen propio) | Delta |
|---|---|---|
| SmolLM3-3B-Base | 0,2074 | -- |
| Battery Energy Storage Specialist (Q4_K_M) | 0,3205 | +0,1131 |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandarizados similares.

## Requisitos de hardware

- Tamano del archivo GGUF Q4_K_M: aproximadamente 1,9 GB, con 3,075 mil millones de parametros.
- VRAM estimada para inferencia: entorno a 2-2,5 GB con Q4_K_M, segun la ventana de contexto efectiva (el contexto no esta documentado).
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090 sobradamente) y tambien en CPU con llama.cpp u Ollama.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, un modelo de 3B en Q4_K_M se ejecuta comodamente en cualquier RTX moderna, A10, L4, A100 o H100.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-battery-energy-storage`), llama.cpp y cualquier runner compatible con GGUF. No consta soporte explicito de vLLM o TGI (estos suelen preferir safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros modelos especializados en el mismo nicho ni de datos comparativos con el modelo base mas alla del examen propio. Los unicos datos comparables son los del propio SmolLM3-3B-Base.

| Modelo | Parametros | Contexto | F1 examen propio (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Battery Energy Storage Specialist | 3,075 B | no disponible | 0,3205 | Apache-2.0 | GGUF en HF y Ollama |
| SmolLM3-3B-Base | 3 B | no disponible | 0,2074 | Apache-2.0 | safetensors en HF |
| Otros especialistas de dominio de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenado exclusivamente en ingles y sobre QA sintetico, cabe esperar sesgo hacia el formato y el vocabulario de ese conjunto.
- Riesgo de alucinacion: el propio autor advierte que "puede ser fluido y equivocado" y recomienda verificar todo dato critico contra fuentes primarias.
- Dominio limitado: el delta de F1 se mide sobre una distribucion sintetica propia; no demuestra dominio real de la materia ni valida recomendaciones de diseno o instalacion.
- Limitaciones de idioma: solo ingles; no hay soporte acreditado de castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo esta declarado como ayuda educativa, no como herramienta de ingenieria.
- Advertencia de seguridad: la instalacion y el mantenimiento de sistemas de baterias requieren personal cualificado, normativa aplicable y procedimientos de fabricante; existen riesgos de alta tension y fuga termica. El modelo no debe usarse para decisiones de instalacion o servicio.
- Longitud de contexto no documentada: limita el uso en conversaciones largas o documentos extensos.
- Modelo pequeno (3B cuantizado a 4 bits): la precision numerica en calculos de capacidad, C-rate o eficiencia debe revisarse manualmente.
- El autor promociona en la model card kits "Pro" de pago con biblioteca de referencia y ejemplos adicionales; el modelo publicado es la edicion demo gratuita.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-battery-energy-storage
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-battery-energy-storage
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Catalogo del autor (kits Pro, contenido de pago): https://drbrentallenjensen.gumroad.com
