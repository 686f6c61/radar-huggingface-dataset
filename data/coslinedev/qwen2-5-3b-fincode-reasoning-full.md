# coslinedev/Qwen2.5-3B-FinCode-Reasoning-Full

## Resumen

FinCode-Reasoning-3B (Full Weights) es un ajuste fino supervisado (SFT) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario coslinedev como iniciativa de investigación open source. El modelo está especializado en la generación de código Python ejecutable para modelado financiero cuantitativo: cálculos de depreciación (DDB), valoración de opciones con Black-Scholes, WACC, escudos fiscales y modelos DCF. La premisa de diseño es delegar la aritmética exacta a un intérprete de Python en lugar de confiar en el cálculo mental del LLM, lo que reduce las alucinaciones numéricas.

Se distribuye como pesos completos fusionados (unos 6,18 GB en dos shards de safetensors), sin necesidad de cargar adaptadores LoRA adicionales. Con 3.085.938.688 parámetros, es un modelo compacto pensado para despliegue local y GPUs de gama consumer o entornos gratuitos como Google Colab T4.

Es relevante para desarrolladores que necesitan un generador de código de dominio financiero ligero, con licencia Apache 2.0 y compatible con el ecosistema transformers y text-generation-inference. No obstante, se trata de un experimento con evaluación preliminar de muestra pequeña (n=100) y sin conjunto de test independiente, por lo que su madurez para producción es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino SFT sobre Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct; sin confirmar en la model card) |
| Tipos de cuantizacion | No se documentan en la model card; el autor cita float16 para inferencia. Al ser arquitectura Qwen2, es compatible con las cuantizaciones habituales del ecosistema (GGUF, AWQ, GPTQ), aunque no estan verificadas por el autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards), con tokenizer.json, chat_template.jinja, config.json y generation_config.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,09 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con la librería Unsloth, orientado a tareas de ingeniería financiera y generación de código Python con manejo explícito de restricciones de frontera (por ejemplo, topes de valor residual en cálculos de depreciación). No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO posteriores al SFT.

La innovación declarada no es arquitectónica sino de flujo de trabajo: el modelo se entrena para emitir scripts ejecutables que un sandbox de Python valida, de modo que el resultado numérico final proviene del intérprete y no de la generación token a token. El repositorio incluye una plantilla de chat Jinja para alinear los turnos de sistema y usuario, y los pesos se distribuyen fusionados (full merged weights) para inferencia directa sin adaptadores.

## Capacidades

- Generación de código Python ejecutable para cálculos financieros: depreciación por doble saldo decreciente (DDB), Black-Scholes, WACC, escudos fiscales y modelos DCF.
- Aplicación de restricciones de frontera en la lógica del código (por ejemplo, `min(book_value * ddb_rate, max(book_value - salvage, 0.0))`).
- Generación de texto conversacional multi-turno mediante plantilla de chat con roles system/user.
- Formato de salida orientado a código limpio y ejecutable, con instrucciones de sistema que el modelo respeta.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte de tool calling, function calling nativo, agentes multi-paso, visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Generación de funciones de amortización y depreciación contable: el modelo produce scripts Python con topes de valor residual y tasas configurables, adecuados para integrarse en un ERP o en un pipeline de cierre contable que ejecute el código en un sandbox.
- Valoración de instrumentos financieros: generación de implementaciones de Black-Scholes y modelos DCF que el equipo cuantitativo puede revisar y ejecutar, reduciendo el tiempo de escritura de utilidades de pricing.
- Automatización de cálculos de WACC y coste de capital: el modelo redacta el código con los parámetros de entrada explícitos, de modo que el analista solo valida los supuestos y ejecuta.
- Asistente interno para analistas financieros: con la plantilla de chat, se puede desplegar un endpoint que traduzca una pregunta de modelado ("calcula el escudo fiscal con estos límites") en código ejecutable, apoyado por un intérprete Python en el backend.
- Docencia y formación en ingeniería financiera: sirve como generador de ejemplos de código con restricciones de negocio, útil para material didáctico donde el estudiante ejecuta y comprueba el resultado.
- Prototipado rápido en entornos con recursos limitados: su huella de 3B parámetros permite desplegarlo en una T4 o en una GPU consumer para pruebas de concepto de pipelines de análisis financiero, sin depender de APIs externas.

## Benchmarks y rendimiento

Evaluación preliminar del autor sobre 100 tareas financieras sintéticas, con el código generado pasado por un sandbox de Python aislado para verificar ejecución y corrección matemática. Latencia medida en Google Colab T4 en float16, sin incluir la sobrecarga del sandbox.

| Configuracion | Pass@1 de codigo | Tasa de sintaxis valida | Latencia media de generacion |
|---|---|---|---|
| FinCode-Reasoning-3B (este modelo) | 98,0 % | 99,5 % | 0,85 s |
| Qwen2.5-3B-Instruct (base) | 82,0 % | 85,0 % | 0,82 s |

El propio autor advierte que la muestra es de n=100 (±4 % de margen estadístico) y que las tareas de test comparten la lógica del generador paramétrico del conjunto de entrenamiento, por lo que no constituyen una evaluación fuera de distribución. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6-8 GB en float16 para los pesos completos, según indica el autor.
- GPU recomendadas: Google Colab T4 (validada por el autor), RTX 3060/4060 Ti de 8-16 GB, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM en float16; con cuantización a 8 o 4 bits el margen aumenta, aunque el autor no publica artefactos cuantizados verificados.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. El uso de llama.cpp, Ollama o vLLM requeriría conversión propia, no documentada por el autor.
- Latencia y throughput: 0,85 s de latencia media de generación por tarea en T4 float16 según la evaluación preliminar; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinCode-Reasoning-3B | ~3,09 B | No disponible | SFT en código financiero sobre Qwen2.5-3B-Instruct | Apache 2.0 | Hugging Face, pesos safetensors |
| Qwen2.5-3B-Instruct (base) | ~3,09 B | No disponible en esta ficha | Instrucción general y código | Apache 2.0 | Hugging Face, amplio ecosistema de cuantizaciones |
| Qwen2.5-Coder-3B-Instruct | ~3,09 B | No disponible en esta ficha | Especializado en código general | Apache 2.0 | Hugging Face, cuantizaciones GGUF y AWQ extendidas |

La comparación directa con modelos financieros especializados de tamaño similar no está disponible en la información proporcionada. Frente a la base, el autor reporta una mejora de 16 puntos en Pass@1 sobre su conjunto sintético; frente a alternativas de código general, la ventaja sería de dominio, no de capacidades generales.

## Limitaciones y advertencias

- Muestra de evaluación pequeña (n=100) con margen de error estimado de ±4 %, insuficiente para conclusiones robustas.
- Las tareas de test comparten lógica con el generador del entrenamiento; no hay evaluación fuera de distribución publicada.
- Dependencia de un intérprete Python: el modelo genera código, pero la corrección matemática solo se garantiza si se ejecuta en un sandbox activo.
- Idiomas: solo inglés documentado, lo que limita su uso en castellano sin evaluación previa.
- Riesgo de alucinación en supuestos financieros y en la selección de fórmulas fuera del dominio de entrenamiento (DDB, Black-Scholes, WACC, DCF, escudos fiscales).
- No se documentan sesgos específicos ni proceso de alineación más allá del SFT; hereda los sesgos del modelo base Qwen2.5-3B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; es un proyecto experimental de un único desarrollador.
- El modelo no debe usarse como asesor financiero ni para decisiones de inversión sin revisión humana y validación independiente de los cálculos.
- El despliegue en producción requeriría verificar la plantilla de chat, el contexto efectivo y las cuantizaciones, no documentados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coslinedev/Qwen2.5-3B-FinCode-Reasoning-Full
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Unsloth (librería de ajuste fino): https://github.com/unslothai/unsloth
- Alrithm API (mencionada por el autor): https://alrithmapi.vercel.app
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
