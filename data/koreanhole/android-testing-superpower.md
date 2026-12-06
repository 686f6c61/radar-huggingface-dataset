# koreanhole/android-testing-superpower

## Resumen

`android-testing-superpower` es un conjunto de adaptadores LoRA en formato MLX (4 bits) publicados por el usuario `koreanhole` para el modelo base `mlx-community/Qwen2.5-Coder-7B-Instruct-4bit`. El modelo resultante, denominado `qwen2.5-coder-superpower-7b` en su version `v4.0-rl-rdpo-v23`, esta especializado en una unica tarea: generar acciones de control de interfaz de Android (toques, texto, deslizamientos) a partir de una jerarquia de UI podada en texto, dentro de un bucle de agente autonomo de pruebas end-to-end.

El proyecto resuelve el problema de la automatizacion de pruebas de aplicaciones moviles: en lugar de escribir scripts de UI fragiles, un agente LLM observa la jerarquia de vistas y decide la siguiente accion. El autor publica tanto los adaptadores como los datasets SFT/DPO libres de fugas, las configuraciones de entrenamiento y los resumenes de benchmarks, lo que permite reproducir el pipeline completo.

La relevancia actual radica en su enfoque de bajo coste: un modelo de 7B cuantizado a 4 bits y adaptado con LoRA, ejecutable en Apple Silicon via MLX, que alcanza resultados competitivos frente a modelos mucho mayores en el benchmark `AndroidControl`. La licencia Apache 2.0 y el formato de adaptador separado facilitan su integracion sin redistribuir los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptadores LoRA sobre pesos cuantizados a 4 bits |
| Parametros totales | 7B (modelo base) + adaptador LoRA con `rank=16`, `scale=16.0`, `num_layers=16` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-Coder-7B-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | 4 bits (MLX) en el modelo base; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | en, ko (segun la model card); el prompt de UI es fundamentalmente textual en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapters.safetensors` + `adapter_config.json`), formato MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `Qwen2.5-Coder-7B-Instruct` cuantizado a 4 bits para el runtime MLX de Apple. La configuracion del adaptador es `rank=16`, `scale=16.0` y `num_layers=16`, es decir, se inyectan capas de bajo rango en 16 capas del transformer. El entrenamiento combina dos fases: SFT (supervised fine-tuning) sobre trayectorias de acciones Android y DPO (direct preference optimization) con una variante que el autor denomina RPO-DPO, orientada a la concision de tokens en acciones identicas mediante los campos `id=` y `pos=`.

El pipeline se apoya en datasets SFT/DPO que el autor declara "zero-leakage": una auditoria sobre todas las particiones de entrenamiento y validacion (`evals/leakage_audit_v23.json`) reporta `leaks_count = 0` y `passed = true`. La evaluacion se realiza con prompts de texto generados por `PrunedUIHierarchy.to_llm_view()`, es decir, el modelo no recibe capturas de pantalla, solo una representacion textual podada del arbol de vistas. El esquema de acciones es de siete tipos: `tap`, `input_text`, `swipe`, `back`, `enter`, `wait` y `home`.

## Capacidades

- Generacion de acciones de control de UI Android en formato estructurado a partir de una jerarquia de vistas textual.
- Razonamiento de agente de un solo paso dentro de un bucle de prueba autonomo (observar UI, decidir accion, ejecutar).
- Comprension de texto de interfaz en ingles y coreano (idiomas declarados).
- Salida concisa de acciones, optimizada para reducir latencia mediante la variante RPO-DPO.
- Integracion como servidor compatible con la API de OpenAI mediante `mlx_lm.server` y el cliente `MLXProvider`.
- No soporta vision: no procesa capturas de pantalla, solo texto de UI.
- No soporta tool calling generico ni function calling fuera del esquema de acciones Android.
- No dispone de modo de razonamiento extendido (thinking mode) ni capacidades de audio.

## Casos de uso

- Pruebas end-to-end de aplicaciones Android en CI/CD: el agente recibe la jerarquia de vistas de un emulador y emite acciones para recorrer flujos de usuario, detectando regresiones en cada build sin mantener scripts de UI manuales.
- Generacion de casos de prueba exploratorios: el modelo puede encadenar acciones sobre pantallas no vistas previamente, lo que permite descubrir rutas de navegacion no cubiertas por la suite de tests existente.
- Automatizacion de pruebas de accesibilidad: combinado con emuladores configurados con tamanos de texto grandes o idiomas distintos, el agente verifica que los flujos siguen siendo operables en esas condiciones.
- Validacion de aplicaciones multi-idioma: al soportar ingles y coreano, puede ejecutar los mismos flujos sobre builds localizadas y comparar la tasa de exito.
- Prototipado rapido de agentes moviles en estaciones de trabajo Apple Silicon: al ser un adaptador MLX de 4 bits, se puede servir en local sin GPU dedicada, lo que reduce el coste de iteracion durante el desarrollo del agente.
- Investigacion en agentes de UI: el autor publica datasets y configuraciones de entrenamiento, de modo que el modelo sirve como linea base reproducible para experimentos de SFT/DPO en control de interfaces.
- Sustitucion de modelos en la nube en pipelines sensibles: al ejecutarse en local con licencia Apache 2.0, permite procesar jerarquias de UI de aplicaciones internas sin enviar datos a terceros.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre particiones congeladas de `AndroidControl` (250 pasos, `--max-tokens 512`), 24 ejecuciones en vivo de `hard_test` y 24 casos `offline`:

| Modelo | AC-Low oficial (latencia) | AC-Low app no vista | AC-High oficial (latencia) | Hard Test TSR (24 runs) / matematicas | Offline global |
|---|---|---|---|---|---|
| `P1-Base-7B` | 65,2 % (6756,8 ms) | 66,4 % | 41,6 % (6688,6 ms) | 58,3 % (14/24) / 0,0 % | 68,4 |
| `P7-RL-DPO-v11` | 64,4 % (7393,7 ms) | no disponible | 39,6 % (7399,9 ms) | 79,2 % (19/24) / 100,0 % | 81,7 |
| `P9b-RL-DPO-v13b` | 78,0 % (6871,8 ms) | 79,4 % | 44,4 % (6867,0 ms) | 70,8 % (17/24) / 50,0 % | 81,2 |
| `DeepSeek-V4.1-Flash` | 82,0 % (4546,0 ms) | 76,6 % | 57,6 % (5205,7 ms) | no disponible | no disponible |
| `P19-RL-RDPO-v23` (campeon) | 82,0 % (6795,1 ms) | 81,3 % (87/107) | 48,4 % (6860,3 ms) | 91,7 % (22/24) / 100,0 % | 85,4 |

Resultados en el benchmark oficial `AndroidWorld` de Google DeepMind (116 tareas, `seed=30`, `n_task_combinations=1`):

| Metrica | Valor |
|---|---|
| Tasa de exito global (116 tareas) | 4,31 % (5/116), IC 95 % Wilson [1,85 %, 9,69 %] |
| Pasos medios | 8,07 |
| Tasa de acciones invalidas | 0,70 % (6/855) |
| Latencia media del modelo | 5574,7 ms |
| Tasa de exito excluyendo 25 tareas de InformationRetrieval (91 tareas) | 5,49 % (5/91), IC 95 % Wilson [2,37 %, 12,22 %] |

## Requisitos de hardware

- VRAM/unified memory estimada: al ser un modelo de 7B en 4 bits, el peso base ocupa aproximadamente 4 GB; con el adaptador y el contexto de inferencia, se recomienda un minimo de 8 GB de memoria unificada. El repo del adaptador ocupa 0,4 GB.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4). En GPUs NVIDIA no es directamente ejecutable sin conversion a otro runtime.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M con al menos 8 GB de memoria unificada. En GPUs de consumo NVIDIA requeriria convertir el adaptador a otro formato (por ejemplo GGUF o safetensors de PyTorch), lo que el autor no documenta.
- Opciones de despliegue: `mlx_lm.server` (documentado por el autor, compatible con la API de OpenAI) y el cliente `MLXProvider` del propio proyecto.
- Latencia y throughput: latencia media reportada de 6795,1 ms en `AC-Low` y 6860,3 ms en `AC-High`; 5574,7 ms de media en `AndroidWorld`. El throughput no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AndroidControl-Low | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `android-testing-superpower` (v23) | 7B (LoRA 4 bits) | no disponible | 82,0 % | Apache 2.0 | Hugging Face, MLX |
| `Qwen2.5-Coder-7B-Instruct` (base) | 7B | no disponible | 65,2 % (medido por el autor como `P1-Base-7B`) | Apache 2.0 | Hugging Face |
| `DeepSeek-V4.1-Flash` | no disponible | no disponible | 82,0 % | no disponible | API propietaria |
| M3A (con GPT-4 Turbo) | no disponible | no disponible | no disponible | no disponible | Benchmark AndroidWorld: 30,6 % |

La comparativa con `DeepSeek-V4.1-Flash` debe interpretarse con cautela: iguala en `AndroidControl-Low` pero queda por debajo en `AndroidControl-High` (48,4 % frente a 57,6 %) y es mas lento (6795 ms frente a 4546 ms).

## Limitaciones y advertencias

- Entrada exclusivamente textual: no procesa capturas de pantalla, solo la jerarquia de vistas podada. Esto limita su aplicacion a interfaces donde el arbol de accesibilidad sea completo y legible.
- Esquema de acciones restringido a siete tipos (`tap`, `input_text`, `swipe`, `back`, `enter`, `wait`, `home`); no incluye `open_app` ni `answer`, por lo que 25 tareas de InformationRetrieval de `AndroidWorld` no pueden superarse estructuralmente.
- Rendimiento bajo en `AndroidWorld` en vivo: 4,31 % de exito global, muy lejos de lineas base con modelos VLM en la nube como M3A (30,6 %). El autor lo atribuye en parte a la ausencia de vision y a la navegacion por lanzador.
- Evaluacion con una sola semilla (`seed=30`) en `AndroidWorld`, lo que reduce la robustez estadistica de los intervalos de confianza reportados.
- Idiomas limitados a ingles y coreano; no se garantiza comportamiento correcto en interfaces en castellano u otras lenguas.
- Dependencia del runtime MLX: no hay pesos en GGUF ni en formato PyTorch publicados, lo que complica el despliegue en infraestructura NVIDIA o en la nube.
- Riesgo de alucinacion en la generacion de acciones: el autor reporta una tasa de acciones invalidas del 0,70 % en `AndroidWorld`, baja pero no nula.
- El modelo es un adaptador, no un modelo completo: requiere descargar el base `mlx-community/Qwen2.5-Coder-7B-Instruct-4bit` por separado.
- Proyecto de un unico autor con 193 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente de los benchmarks publicados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen2.5-Coder antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/koreanhole/android-testing-superpower
- Repositorio del proyecto: https://github.com/koreanhole/android-testing-superpower
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit
- Benchmark AndroidWorld (Google DeepMind): no disponible en los resultados de busqueda proporcionados
- Paper o blog tecnico del autor: no disponible en los resultados de busqueda proporcionados
