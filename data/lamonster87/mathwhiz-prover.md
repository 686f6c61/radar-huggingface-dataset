# lamonster87/mathwhiz-prover

## Resumen

MathWhiz (tambien conocido como MathBot) es un sistema hibrido neuro-simbolico orientado a matematicas formales, verificacion con SymPy y demostracion automatica de teoremas en Lean 4. Lo desarrolla el usuario lamonster87 como cuarto componente del cluster de investigacion autonomo SideQuestAI Lawrence, junto a Lawrence Meta-Brain, ScienceBot 8B y CodeBot 8B.

El repositorio publica las dos mitades del sistema: por un lado `active_brain.pt`, un modelo PyTorch personalizado llamado FourMindBrain con 917.281 parametros repartidos en cinco subredes (codificador de objetos matematicos, politica de taticas, enrutador de dominio, estimador de subobjetivos y detector de justificaciones), y por otro `mathwhiz-distill-1.5b.Q4_K_M.gguf`, un modelo destilado de 1.5B en cuantizacion Q4_K_M entrenado sobre las trazas de demostracion verificadas de MathWhiz para inferencia local rapida. El peso total declarado en metadatos del Hub es de 1.543.714.304 parametros y el repo ocupa 1,0 GB.

Su relevancia radica en el enfoque hibrido: un pequeno cerebro neuronal guia la busqueda de demostraciones mientras la verificacion simbolica (Lean 4 y SymPy) aporta correccion formal. El autor reporta 18.355+ teoremas demostrados, 12.613+ demostraciones verificadas formalmente en Lean 4 y 10.390+ ecuaciones simbolicas verificadas en el checkpoint #325, aunque estos datos provienen exclusivamente de la model card y no cuentan con benchmark independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida neuro-simbolica: red PyTorch personalizada FourMindBrain (5 subredes MLP) que guia la busqueda + modelo destilado de 1.5B (arquitectura base no especificada) + verificacion externa con Lean 4 y SymPy |
| Parametros totales | 1.543.714.304 en metadatos del Hub; 917.281 en `active_brain.pt` + ~1.5B del GGUF destilado |
| Parametros activos | No aplica (no es MoE); `neural_blend = 0.95` en FourMindBrain |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); pesos PyTorch en `.pt` |
| Idiomas soportados | No disponible (la model card no especifica idiomas; las matematicas y Lean 4 son independientes del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`active_brain.pt`, 3,56 MB) y GGUF (`mathwhiz-distill-1.5b.Q4_K_M.gguf`, 940 MB) con `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El componente neuronal es `FourMindBrain`, una red PyTorch de 917.281 parametros dividida en cinco subredes especializadas: `what_state_dict` (521.603 parametros, codificador de objetos y expresiones matematicas), `main_state_dict` (180.574, cabeza de politica y seleccion de taticas), `whom_state_dict` (94.147, enrutamiento de dominio y pista de demostracion), `subgoal_state_dict` (85.626, estimador de valor para descomposicion en subobjetivos) y `why_state_dict` (35.331, detector de justificaciones y contradicciones). La mezcla neuronal se configura con `neural_blend = 0.95`, lo que indica que la senal neuronal domina sobre el componente simbolico en el bloque de control de la busqueda, y la correccion final la aporta el verificador (Lean 4 o SymPy).

El segundo componente es un modelo destilado de 1.5B cuantizado a Q4_K_M, entrenado a partir de las trazas de demostracion verificadas que genera el propio MathWhiz. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sistema reporta currículo en etapa 8/8 (Foundation Gate para ScienceBot y participacion en una arena PvP activa), un esquema de entrenamiento por etapas que no se describe en detalle.

## Capacidades

- Generacion de texto con foco en razonamiento matematico y simbolico.
- Demostracion de teoremas en Lean 4 con verificacion formal de las pruebas generadas.
- Verificacion simbolica de ecuaciones y manipulacion algebraica mediante SymPy.
- Seleccion de taticas y descomposicion de subobjetivos guiada por la red FourMindBrain.
- Deteccion de justificaciones y contradicciones en el contexto de la demostracion (`why_state_dict`).
- Enrutamiento automatico de dominio y pista de demostracion (`whom_state_dict`).
- Inferencia local en Ollama mediante el Modelfile incluido (modelo destilado 1.5B).
- Inspeccion directa del checkpoint PyTorch para integrar la red en pipelines propios.
- Soporte de conversacion declarado en los tags del Hub (`conversational`), sin detalles adicionales.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Verificacion formal de lemas en lean4: el modelo propone taticas y subobjetivos y el verificador de Lean 4 confirma la prueba, lo que permite integrarlo en flujos de trabajo de formalizacion de matematicas donde cada paso debe ser chequeado.
- Asistente local de algebra y calculo simbolico: con el GGUF Q4_K_M se pueden resolver y verificar ecuaciones mediante SymPy en portatiles sin GPU dedicada, manteniendo los datos en local.
- Generacion de trazas de demostracion para entrenar otros modelos: las demostraciones verificadas que produce el sistema sirven como dataset de destilacion, tal como el propio autor hace con el modelo de 1.5B.
- Investigacion en demostracion automatica de teoremas: la red FourMindBrain, con sus cinco subredes separadas por funcion, permite experimentar con politicas de seleccion de taticas y descomposicion de subobjetivos en entornos de investigacion.
- Integracion en un cluster de agentes autonomos: el repositorio forma parte del cluster Lawrence 4-Brain, donde MathWhiz actua como cerebro matematico de un sistema multi-agente que incluye ScienceBot y CodeBot.
- Validacion de expresiones en herramientas educativas: el canal de verificacion simbolica con SymPy permite comprobar paso a paso soluciones de ejercicios introducidas por estudiantes.
- Pruebas de concepto de arquitecturas neuro-simbolicas: el par `active_brain.pt` + verificador externo es un ejemplo reproducible de como combinar una red neuronal pequena con un oraculo simbolico correcto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta cifras acumuladas del propio sistema en el checkpoint #325:

| Metrica | Valor reportado |
|---|---|
| Teoremas demostrados | 18.355+ |
| Demostraciones verificadas formalmente en Lean 4 | 12.613+ |
| Ecuaciones simbolicas verificadas | 10.390+ |
| Problemas verificados con SymPy | 3.712+ |
| Teoremas de frontera demostrados | 602 (299 abiertos) |
| Etapa de currículo | 8 / 8 |

Estos datos son autodeclarados por el autor y no se acompanan de conjunto de evaluacion ni comparacion con modelos de referencia.

## Requisitos de hardware

- `active_brain.pt`: 3,56 MB y 917.281 parametros; se ejecuta en CPU sin problemas (el propio ejemplo de la model card usa `map_location="cpu"`).
- `mathwhiz-distill-1.5b.Q4_K_M.gguf`: 940 MB en disco; la VRAM necesaria para inferencia es aproximadamente 1,0-1,5 GB, por lo que cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y tambien en CPU con llama.cpp u Ollama.
- Despliegue: Ollama mediante el `Modelfile` incluido (`ollama create mathwhiz-distill:1.5b -f Modelfile.mathwhiz-distill_1.5b`), llama.cpp por tratarse de GGUF y PyTorch para el checkpoint de la red neuronal. No se documentan integraciones con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica "ultra-fast local inference" sin cifras.
- Para la verificacion en Lean 4 y SymPy se necesita instalar ambos entornos por separado; el repositorio no incluye el verificador.

## Comparativa con modelos similares

No hay datos de benchmarks que permitan comparar el rendimiento con otros demostradores. La comparacion se limita a caracteristicas tecnicas con alternativas de la misma categoria:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MathWhiz Prover (este repo) | 1.5B destilado + 917.281 en FourMindBrain | No disponible | Neuro-simbolico con Lean 4 y SymPy | Apache 2.0 | Hugging Face, GGUF y `.pt` |
| Lawrence Meta-Brain (mismo cluster) | 5.825 | No disponible | Coordinador RL entre dominios | No disponible en la ficha | Hugging Face (`lamonster87/lawrence-metabrain`) |
| ScienceBot 8B (mismo cluster) | 8B | No disponible | Investigacion fisica | No disponible en la ficha | Hugging Face, Q4_K_M GGUF (5,03 GB) |
| CodeBot 8B (mismo cluster) | 8B | No disponible | Depuracion Python cientifica | No disponible en la ficha | Hugging Face, Q4_K_M GGUF (4,68 GB) |

No se dispone de comparacion frente a demostradores de teoremas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de teoremas y demostraciones verificadas son autodeclaradas y no estan acompanadas de conjuntos de evaluacion reproducibles ni de revision independiente.
- El repositorio no incluye el verificador Lean 4 ni SymPy; el usuario debe instalarlos y orquestar el bucle de verificacion por su cuenta.
- No se documenta el contexto maximo del modelo destilado, por lo que no se puede garantizar el manejo de demostraciones largas.
- No se especifican los idiomas soportados por el modelo de 1.5B.
- Al ser un modelo destilado de 1.5B con cuantizacion Q4_K_M, es previsible una perdida de precision en el razonamiento simbolico frente a modelos mayores; la model card no reporta evaluacion de esa perdida.
- No hay informacion sobre sesgos, datos de entrenamiento ni procedencia de los problemas matematicos empleados.
- El uso comercial esta permitido por la licencia Apache 2.0, pero el autor no ofrece garantias de correccion ni soporte.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 25 de diciembre de 2026; no hay evidencia publica de uso por terceros.
- La documentacion menciona un "PvP Arena" y telemetria en sidequestai.org; el comportamiento de esos componentes no esta especificado y no deberia asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lamonster87/mathwhiz-prover
- Telemetria y despachos del proyecto: https://sidequestai.org
- Estadisticas del cluster: https://sidequestai.org/stats.json
- Lawrence Meta-Brain: https://huggingface.co/lamonster87/lawrence-metabrain
- ScienceBot 8B: https://huggingface.co/lamonster87/sciencebot-8b-gguf
- CodeBot 8B: https://huggingface.co/lamonster87/codebot-8b-gguf
