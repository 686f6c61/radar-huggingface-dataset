# ggufvault/keyboard-gemma4-e2b-GGUF

## Resumen

keyboard-gemma4-e2b-GGUF es la version cuantizada en formato GGUF del modelo makes-sense/keyboard-gemma4-e2b, un ajuste fino de google/gemma-4-E2B-it orientado a tareas de teclado: autocompletado de texto, correccion de erratas y filtrado de mensajes de riesgo. Lo publica el usuario ggufvault, que actua como cuantizador y no como autor del modelo original. El pipeline declarado es image-text-to-text, por lo que conserva capacidad multimodal de vision heredada de la arquitectura Gemma 4.

El modelo parte de Gemma 4 E2B con backbone de tipo `Gemma4ForConditionalGeneration` y unos 5,10B parametros reportados en la model card (4.628.569.635 segun los metadatos del Hub). Incluye proyecciones multimodales (mmproj) y una plantilla de chat de Gemma 4 con soporte de tool calling. La cuantizacion se realiza con llama.cpp en variantes estaticas K-quant (Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en Ollama, LM Studio, Jan y Open WebUI.

Su relevancia practica reside en que el ajuste fino mejora de forma medible tareas especificas de asistencia de escritura frente al modelo base, manteniendo una huella que puede ejecutarse en equipos de consumo. La licencia Apache 2.0 facilita su integracion comercial, aunque el modelo solo esta entrenado y declarado para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, linaje google/gemma-4-E2B-it) |
| Parametros totales | 5,10B segun la model card; 4.628.569.635 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 en su variante E2B, una arquitectura multimodal de tipo transformer condicional que procesa texto e imagenes mediante proyecciones multimodales separadas (mmproj). Sobre esa base, makes-sense aplica un ajuste fino con datos del dataset propietario makes-sense/keyboard-train, orientado a tres tareas: completado de texto, correccion de erratas y clasificacion de riesgo de mensajes. La model card cita tecnicas de entrenamiento como GRPO (Group Relative Policy Optimization) y una tecnica denominada halo, si bien no se detallan los hiperparametros ni el numero total de tokens de entrenamiento.

La cuantizacion la realiza ggufvault mediante llama.cpp con un corpus de calibracion hibrido (bartowski_v6) que combina conversacion multiturno, funcion/tool calling, matematicas con cadena de pensamiento y codigo. La plantilla de chat es la plantilla canonica de Gemma 4 turn format, con tokens de parada `<turn|>` y `<eos>`. El repositorio ocupa 13,4 GB e incluye multiples archivos GGUF de distintos niveles de cuantizacion, ademas de las proyecciones mmproj necesarias para inferencia multimodal.

## Capacidades

- Generacion de texto y completado de escritura asistido por teclado, con mejora medida frente al modelo base.
- Correccion de erratas y errores tipograficos, con y sin contexto previo.
- Clasificacion y filtrado de mensajes de riesgo (guard), orientado a seguridad en entradas de usuario.
- Capacidad multimodal de vision por imagen, con pipeline image-text-to-text y soporte mmproj.
- Soporte de tool calling / function calling a traves de la plantilla de chat de Gemma 4.
- Razonamiento multietapa mediante cadena de pensamiento, con etiquetas think integradas en la plantilla.
- Capacidades conversacionales multiturno.
- Solo ingles; no declara soporte de otros idiomas.

## Casos de uso

- Asistente de escritura local en el navegador o IDE: el modelo completa frases y sugiere texto a partir del contexto inmediato, con la ventaja de que la mejora de keystrokes saved por prompt respecto al base es de +0,443 en chat y +0,154 en mensajes de commit.
- Correccion ortografica en tiempo real: con una tasa de aciertos medida de +10,4 keystrokes saved por 100 palabras en chat con 1 erratra cada 50, puede integrarse en editores de texto o campos de formulario para corregir sobre la marcha.
- Revision de mensajes de commit: el modelo esta ajustado especificamente a mensajes de commit, con +1,441 keystrokes saved respecto al base, por lo que encaja en pipelines de revision o plantillas de commit de un repositorio.
- Moderacion ligera de entradas: la metrica de guard alcanza un 95,1% de retencion de mensajes riesgosos con 20 falsos positivos por cada 1.000, lo que permite filtrar entradas de usuario en chat o formularios publicos antes de llegar a un modelo mayor.
- Asistencia de escritura offline y privada: al distribuirse en GGUF para llama.cpp, Ollama o LM Studio, puede ejecutarse en un portatil sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado de agentes con tool calling: la plantilla de chat y el soporte de function calling permiten conectar el modelo a herramientas locales (busqueda, ejecucion de comandos, bases de datos) en flujos de varios pasos.
- Analisis de capturas con texto: el soporte mmproj permite procesar imagenes que contengan texto escrito, como capturas de formularios o mensajes, para extraer o autocorregir contenido en flujos locales.

## Benchmarks y rendimiento

Datos copiados de la model card de makes-sense/keyboard-gemma4-e2b (referencia previa a la cuantizacion; no hay benchmarks especificos del GGUF cuantizado):

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | Este modelo | Cambio |
|---|---|---|---|---|
| Complete (keystrokes saved por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| Complete (keystrokes saved por prompt) | commit messages | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Fix (keystrokes saved por 100 palabras, 1 error cada 50) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| Fix (keystrokes saved por 100 palabras, 1 error cada 50) | commit messages | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| Fix (keystrokes saved por 100 palabras, 1 error cada 50) | erratas reales de commits | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (balanced accuracy) | mensajes mixtos | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (risky messages with 20 false holds per 1.000) | mensajes mixtos | 78,1% | 95,1% | +19,1 pts [+10,4, +24,9] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni mediciones de rendimiento tras la cuantizacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo GGUF ocupa 13,4 GB, por lo que cada nivel de cuantizacion ocupa una fraccion de ese total (Q4_K_M aproximadamente entre 3 y 3,5 GB, Q6_K alrededor de 4,5 GB, cifras no confirmadas en la documentacion).
- GPU recomendadas: no disponible en la informacion proporcionada. Para un modelo de ~5B en Q4_K_M, cabria en GPUs de consumo con 6-8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090); en GPUs de datacenter no se indica.
- Compatibilidad con consumer GPU: probable en 8 GB o mas con cuantizaciones Q4_K_M y Q5_K_M, siempre que los pesos y el mmproj se ajusten al presupuesto de memoria. No hay verificacion oficial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. TheBloke-style runtimes no aplican; usa K-quants estaticos via llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keyboard-gemma4-e2b-GGUF (este) | 5,10B (card) / 4,63B (metadatos) | no disponible | Mejora sobre base en Complete, Fix y Guard (tabla anterior) | apache-2.0 | GGUF en Hugging Face |
| makes-sense/keyboard-gemma4-e2b | no disponible | no disponible | Referencia de los benchmarks citados | apache-2.0 (heredada del base) | pesos en Hugging Face |
| ggufvault/keyboard-gemma4-e2b-i1-GGUF | no disponible | no disponible | No disponible | apache-2.0 (heredada) | GGUF con iQuants en Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | Base de partida, resultados en tabla de benchmarks | no disponible | pesos en Hugging Face |

No se dispone de comparativas con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo esta declarado unicamente para ingles y no se recomienda su uso en castellano u otros idiomas.
- Ajuste especifico: el fine-tuning esta orientado a tareas de teclado, autocompletado y correccion; no es un modelo generalista y puede degradarse en tareas fuera de ese dominio.
- Riesgo de alucinacion: como todos los transformer autoregresivos, puede generar contenido incorrecto, especialmente con poca precision o entradas ambiguas; las metricas de Fix (keystrokes saved) son positivas pero bajas en valor absoluto (+3,6 a +10,4), lo que indica que el margen de correccion es limitado.
- Guard con falsos positivos: aunque retiene el 95,1% de mensajes riesgosos, aun produce 20 falsos positivos por cada 1.000, lo que puede bloquear mensajes legitimos si se usa como unico filtro.
- Latencia de vision: el soporte mmproj anade coste computacional y no hay datos de latencia; su uso en entornos con restricciones de tiempo real no esta cuantificado.
- Cuantizacion y calidad: los K-quants (Q4_K_M en especial) pueden introducir degradaciones frente a los pesos originales; no hay evaluacion publicada del efecto de la cuantizacion en los benchmarks.
- Datos no disponibles: contexto, composicion exacta del dataset de entrenamiento, uso de RLHF/DPO y requisitos de GPU no estan documentados.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia original del modelo base Gemma 4 E2B, que no se detalla en la informacion disponible.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-GGUF
- Modelo base: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Linaje upstream: https://huggingface.co/google/gemma-4-E2B-it
- Variante iQuant: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- llama.cpp: https://github.com/ggml-org/llama.cpp
