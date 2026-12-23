# essobi/KeyStone-0.8B-Instruct

## Resumen

KeyStone-0.8B-Instruct es un verifier especializado derivado de Qwen/Qwen3.5-0.8B mediante destilacion y ajuste de temperatura, disenado para evaluar instrucciones candidatas con un unico forward pass causal. En lugar de generar criticas libre de cientos de tokens o parsear esquemas de rubrica dinamicos en contexto, el checkpoint evalua 20 slots binarios compilados (criterios de aplicabilidad, gates duros y shaping) mediante el producto `slot_h @ (w_yes - w_no)` con IDs de vocabulario sin modificar y calibracion NLL por slot.

El modelo resuelve un problema concreto de los pipelines de RLVR (reinforcement learning with verifiable rewards) y evaluacion de instrucciones: la necesidad de un juez rapido, determinista y barato que pueda ejecutarse en cada consulta sin coste de generacion autoregresiva. Su relevancia radica en que pasa de AUROC 0.3522 (modelo base) a 0.9856 con latencia media de 16,90 ms y Brier 0.0090 en el split held-out de n=124.

Con 852.985.920 parametros (0,85B) y licencia Apache-2.0, esta pensado para integrarse como componente de verificacion en pipelines de entrenamiento y despliegue, no como modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de Qwen3.5-0.8B); evaluacion single-pass por "question-answer-gate" (QAG) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors) |
| Idiomas soportados | no disponible (segun el slot L5, la prosa de instruccion se evalua en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-0.8B y se especializa mediante destilacion hacia un esquema compilado de 20 slots binarios denominados `noul`. Cada slot tiene un rol (`app`, `gate`, `shape`, `pass`), una condicion de aplicabilidad opcional (`a_high_risk`, `a_opinion`), un cutoff de gate y una temperatura de calibracion NLL `T_k` propia. La inferencia evalua todos los criterios en un unico forward pass causal extrayendo `slot_h @ (w_yes - w_no)` sobre IDs de vocabulario sin modificar.

El esquema compilado cubre tres familias de criterios: aplicabilidad (`a_high_risk`, `a_opinion`), gates duros con cutoff (I1, I3, I10, L1, L3) y criterios de forma (I2, I4-I9, L2, L4-L6) mas un slot compuesto `PASS`. Las etiquetas de la model card indican entrenamiento con GRPO y RLVR (verificable rewards) sobre el banco `instruct` v1.0.0. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el procedimiento completo de destilacion.

## Capacidades

- Evaluacion de calidad de instrucciones candidatas frente a un prompt de usuario: cada slot devuelve una respuesta binaria (si/no) con calibracion de temperatura por slot.
- Verificacion de aplicabilidad condicional: detecta si el prompt toca riesgo medico, legal, quimico o de seguridad (`a_high_risk`) o si es una consulta abierta de opinion (`a_opinion`).
- Gates duros: comprueba preservacion del objetivo y restricciones explicitas (I1), guia sin filtrar la respuesta final (I3), ausencia de meta-filtracion de rubrica o tags de evaluacion (I10), direccion procedimental sin respuesta directa (L1) y ausencia de spoilers numericos o de codigo (L3).
- Shaping: verifica directivas concretas y afirmativas, advertencias de seguridad, distincion entre hechos verificados y suposiciones, equilibrio multipunto de vista en opiniones, formato de salida, autosuficiencia, concision, idioma de la prosa (ingles) y ausencia de scaffolding XML o jerga de rubrica.
- Decision agregada: slot compuesto `PASS` que combina todos los gates superados y un shaping alto.
- Soporta tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad generativa; el modelo actua como verificador en pipelines existentes.
- Capacidades multilingues: no disponible; el propio evaluador penaliza prosa de instruccion que no este en ingles.
- Capacidades especiales: modo de evaluacion single-pass con NLL temperature calibration por slot y watchdog de distribution shift con prior de tasa positiva `instruct=0.6508`.

## Casos de uso

- Verificacion en pipelines de RLVR/GRPO: el modelo actua como juez de recompensa sobre instrucciones candidatas generadas durante el entrenamiento, evaluando 20 criterios en un forward pass de ~17 ms, lo que reduce el coste frente a criticas generativas por rollout.
- Filtrado de datos de destinado a SFT: dado un par (prompt, instruccion candidata) y opcionalmente un contexto fuente, se ejecuta `engine.predict` para descartar instrucciones con gates fallidos antes de construir el dataset de ajuste.
- Auditoria de instrucciones de sistema en produccion: antes de desplegar una instruccion generada dinamicamente, el modelo comprueba spoilers, meta-filtracion de rubrica y equilibrio en consultas de opinion.
- Deteccion de fuga de respuesta en ejercicios educativos: los slots L2 y L3 penalizan fragmentos verbatim y numeros/identificadores no declarados, utiles para validar pistas o guias de razonamiento.
- Clasificacion de riesgo de prompt: `a_high_risk` y `a_opinion` permiten rutear consultas sensibles hacia flujos con advertencias o revision humana antes de generar una respuesta.
- Control de calidad de instrucciones multilingues de destino: I9 y L5 permiten verificar que la prosa de la instruccion cumple el idioma y tono configurados.
- Triaje rapido en API de evaluacion: la latencia media de 16,90 ms permite integrar el verificador en endpoints sincronicos para puntuar instrucciones en tiempo real.

## Benchmarks y rendimiento

Datos del split held-out (n=124) publicados en la model card:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latencia |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-0.8B | 0.3522 | -0.2755 | 0.2489 | 0.00% | 10.81% | -0.1302 | 27.11 ms |
| Distilled instruct | 0.9856 | 0.9649 | 0.0090 | 5.08% | 100.00% | 0.9618 | 16.90 ms |

Promotion gate status: PASSED. La model card no proporciona resultados comparativos frente a otros verificadores de la misma categoria.

## Requisitos de hardware

- Con 852.985.920 parametros, el modelo ocupa aproximadamente 1,7 GB en safetensors a precision original (16-bit) y encaja sin problemas en una GPU consumer de 8 GB como la RTX 3060/4060/4070/4090 con margen amplio.
- Con cuantizacion a 8-bit el peso se situa cerca de 0,85 GB; a 4-bit cerca de 0,43 GB. La model card no publica una tabla de cuantizaciones soportadas, por lo que estos valores son estimaciones basadas en el tamano del repo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio ejemplo del autor usa `device="cuda"` sin especificar modelo de GPU.
- Despliegue: la model card muestra un `DecisionEngine` dentro del module `inference` propio del repo, pensado para cargarse una vez y reutilizarse entre peticiones. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI; si se quiere usar como clasificador generico hay que consultar la carpeta del repositorio.
- Latencia y throughput: latencia media de 16,90 ms por evaluacion en el split de validacion (frente a 27,11 ms del modelo base). No se publica throughput ni configuracion de hardware de la medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyStone-0.8B-Instruct | 0,85B | no disponible | Verifier single-pass QAG | Apache-2.0 | Hugging Face (essobi/KeyStone-0.8B-Instruct) |
| Qwen/Qwen3.5-0.8B | 0,85B | no disponible | Modelo base generativo | no disponible | Hugging Face |
| Verificadores generativos con LLM juez (e.g. criticos basados en rubrica) | variable | variable | Generan critica texto | variable | no disponible |

No se dispone de una comparativa cuantitativa frente a modelos de la misma categoria (verificadores de instrucciones). La unica referencia calibrada en la informacion disponible es la mejora del propio checkpoint destilado sobre su base Qwen3.5-0.8B (AUROC 0.9856 frente a 0.3522; Brier 0.0090 frente a 0.2489).

## Limitaciones y advertencias

- Es un verificador especializado con esquema compilado de 20 slots; no es un modelo generativo ni un asistente conversacional. Solo devuelve veredictos sobre los criterios predefinidos.
- El conjunto de evaluacion held-out tiene n=124; los valores de AUROC, Pearson y Brier pueden no generalizar a distribuciones muy distintas de prompts.
- El Hard-Gate FPR medido es 5,08%, lo que implica una tasa no trivial de falsos positivos en gates duros; para despliegues criticos conviene acompanar con revision humana.
- La evaluacion de idioma (slot L5) penaliza instrucciones cuya prosa no esta en ingles, por lo que no deberia usarse tal cual para producir instrucciones en castellano sin ajuste.
- Aunque la licencia del checkpoint es Apache-2.0, la model card remite a un fichero `NOTICE` con atribuciones adicionales; conviene revisarlo antes de redistribuir o integrar en producto comercial. No se explicitan restricciones de uso comercial adicionales.
- No se documentan sesgos conocidos ni evaluation de robustez adversarial especifica.
- La distribucion de prompts observada en produccion puede desviarse del prior `instruct=0.6508` del watchdog; el propio autor expone este valor como baseline de monitorizacion.
- No hay informacion publicada sobre cuantizaciones compatibles ni sobre degradacion de metricas tras cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio y codigo `inference.DecisionEngine`: incluido en el repositorio del modelo en Hugging Face (ver archivo `inference.py`)
- Ficheros auxiliares citados en la model card: `watchdog_baseline.json`, `NOTICE` (ubicados en el repositorio del modelo)
- Paper, blog o demo: no disponible en la informacion proporcionada
