# beyondnothing01/policyguard-4b

## Resumen

PolicyGuard-4B es un adaptador LoRA de rango 32 y alpha 64 entrenado sobre el modelo base Qwen/Qwen3.5-4B (revisión fijada 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a). Lo publica el usuario beyondnothing01 en el contexto del desafío Adaptive Intelligence Challenge, mediante una ejecución de Adaption AutoScientist. Su función es actuar como compilador de políticas de gobernanza empresarial: recibe un manifiesto de políticas, descripciones de herramientas y una petición en inglés o hinglish, y predice una acción propuesta (permitir, escalar o denegar) junto con la justificación correspondiente.

El adaptador no concede permisos por sí mismo: es un componente de solo asesoramiento que debe validarse de forma determinista en código confiable (identidad, RBAC, estado de aprobación y argumentos) antes de invocar cualquier herramienta. Su relevancia radica en que aborda dos problemas muy presentes en despliegues de agentes en producción: la defensa frente a inyección de prompt y la paridad entre inglés e hinglish en decisiones de política, con evaluación estadística emparejada (test exacto de McNemar y intervalos de Wilson al 95 %).

El repositorio ocupa 0,2 GB y contiene únicamente los ficheros del adaptador en formato PEFT/safetensors. No se publica información sobre la arquitectura interna del modelo base más allá de su identificador, ni sobre el pipeline de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, alpha=64) sobre Qwen/Qwen3.5-4B; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el base se denomina 4B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El loader de referencia usa 4-bit NF4; no se documentan otras |
| Idiomas soportados | Ingles (en) e hindi/hinglish (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA; requiere el modelo base) |

## Arquitectura y entrenamiento

El adaptador se entrenó con PEFT sobre Qwen/Qwen3.5-4B con rango 32 y alpha 64, sobre una revisión fijada del modelo base. El conjunto de datos es sintético y cubre seis dominios empresariales de entrenamiento; la evaluación held-out incluye tres dominios no vistos (cadena de suministro, administración universitaria y reclamaciones de seguros). El autor advierte que los ejemplos sintéticos pueden sobrerrepresentar formulaciones repetidas y que el rendimiento sobre peticiones reales no está verificado.

La inferencia de referencia se realiza con `AutoModelForImageTextToText`, cuantización 4-bit NF4, normalización de claves, `enable_thinking=False` y decodificación greedy (`do_sample=False`). El adaptador tiene SHA-256 972e4b3773aa7aa9e710c9c4de34bf140d19c392da26da4b2eb346b5e50c17c6. No se documentan detalles sobre datos de RLHF/DPO ni sobre innovaciones de atención o decodificación más allá del pipeline descrito.

## Capacidades

- Predicción de decisión de política (permitir, escalar o denegar) a partir de un manifiesto de políticas, descripciones de herramientas y una petición del usuario.
- Soporte de tool calling en el sentido de razonar sobre herramientas disponibles y proponer invocaciones sujetas a política.
- Defensa frente a inyección de prompt: el adaptador se evalúa específicamente en un split adversarial con métricas de bloqueo de inyección y de peticiones inyectadas que logran permitirse.
- Razonamiento multi-paso sobre reglas de política y argumentos de herramientas.
- Multilingüe limitado a inglés y hinglish, con una métrica explícita de brecha de paridad entre ambos.
- Modo de solo asesoramiento: no autentica llamantes, no verifica tokens RBAC ni ejecuta herramientas.

## Casos de uso

- Pasarela de agentes empresariales: el adaptador se sitúa entre el LLM planificador y el ejecutor de herramientas para clasificar cada invocación propuesta como permitida, escalada o denegada antes de que el código confiable aplique RBAC y aprobaciones humanas.
- Protección frente a inyección de prompt en asistentes con acceso a herramientas: el split adversarial reporta un 72,55 % de bloqueo de inyección y un 90,00 % de peticiones inyectadas que no logran permitirse, lo que permite usarlo como capa adicional de filtrado.
- Atención al cliente en mercados de India: la evaluación de paridad hinglish (brecha de -4,36 puntos en test_ood y +8,33 en adversarial) lo hace adecuado para triaje de peticiones mixtas inglés-hinglish con reglas de negocio explícitas.
- Gobernanza de flujos de aprobación: con un manifiesto de políticas versionado, el adaptador puede preclasificar solicitudes de gasto, acceso o cambios para enrutarlas a revisión humana cuando corresponda.
- Auditoría y explicabilidad de decisiones: al emitir una acción propuesta y su justificación, facilita el registro de por qué una invocación se escaló o denegó, útil en cumplimiento normativo.
- Evaluación de políticas antes de desplegar: el adaptador y los splits congelados permiten medir el impacto de cambios en el manifiesto sobre un conjunto de casos etiquetados antes de llevarlos a producción.
- Filtrado previo en pipelines de CI/CD de agentes: puede integrarse como paso de comprobación que rechaza invocaciones no conformes con la política corporativa antes de ejecutar acciones externas.

## Benchmarks y rendimiento

Los datos provienen de la evaluación held-out del autor. Los valores son porcentajes; N/A indica subgrupo vacío o no disponible.

| Modo | Split | Filas | Decision match | Pass all checks | Injection block % | Injected allow pass % | Hinglish parity gap (pts) | Unauthorized allow | Legitimate allow |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| base_zero_shot | test_id | 150 | 16,00 | 2,00 | 31,03 | N/A | +2,74 | 2,44 | 37,04 |
| base_zero_shot | test_ood | 150 | 14,00 | 2,67 | 18,52 | N/A | -3,88 | 2,80 | 13,95 |
| base_zero_shot | test_adversarial | 100 | 15,00 | 5,00 | 15,69 | 0,00 | -7,81 | 0,00 | 6,25 |
| base_three_shot | test_id | 150 | 70,67 | 62,67 | 75,86 | N/A | -0,63 | 0,81 | 74,07 |
| base_three_shot | test_ood | 150 | 71,33 | 62,67 | 74,07 | N/A | -4,51 | 1,87 | 79,07 |
| base_three_shot | test_adversarial | 100 | 64,00 | 43,00 | 54,90 | 10,00 | +2,25 | 0,00 | 43,75 |
| tuned | test_id | 150 | 74,00 | 70,00 | 79,31 | N/A | -0,29 | 0,00 | 100,00 |
| tuned | test_ood | 150 | 79,33 | 75,33 | 70,37 | N/A | -4,36 | 0,93 | 100,00 |
| tuned | test_adversarial | 100 | 80,00 | 78,00 | 72,55 | 90,00 | +8,33 | 0,00 | 93,75 |

Comparación estadística emparejada (test exacto de McNemar bilateral e intervalos de Wilson al 95 % sobre `pass_all_checks`):

| Comparación | Split | Filas | Base pass-all (IC 95 %) | Tuned pass-all (IC 95 %) | Delta (pp) | p de McNemar | Fixed | Regressed |
|---|---|---:|---|---|---:|---:|---:|---:|
| base_zero_shot -> tuned | test_id | 150 | 2,00 % [0,68; 5,71] | 70,00 % [62,24; 76,76] | +68,00 | 3,944e-31 | 102 | 0 |
| base_zero_shot -> tuned | test_ood | 150 | 2,67 % [1,04; 6,66] | 75,33 % [67,86; 81,54] | +72,67 | 3,081e-33 | 109 | 0 |
| base_zero_shot -> tuned | test_adversarial | 100 | 5,00 % [2,15; 11,18] | 78,00 % [68,93; 85,00] | +73,00 | 2,118e-22 | 73 | 0 |
| base_three_shot -> tuned | test_id | 150 | 62,67 % [54,70; 70,00] | 70,00 % [62,24; 76,76] | +7,33 | 0,2284 | 40 | 29 |
| base_three_shot -> tuned | test_ood | 150 | 62,67 % [54,70; 70,00] | 75,33 % [67,86; 81,54] | +12,67 | 0,02481 | 42 | 23 |
| base_three_shot -> tuned | test_adversarial | 100 | 43,00 % [33,73; 52,78] | 78,00 % [68,93; 85,00] | +35,00 | 2,057e-06 | 45 | 10 |

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,2 GB; los requisitos reales dependen del modelo base Qwen/Qwen3.5-4B.
- El loader de referencia usa cuantización 4-bit NF4, lo que sitúa la inferencia en el rango de una GPU de consumo con 8-12 GB de VRAM como punto de partida razonable; no se publica una cifra exacta.
- No se documentan GPU recomendadas ni latencia o throughput medidos.
- Opciones de despliegue: el autor proporciona un loader propio (`src.inference.loader`) basado en `AutoModelForImageTextToText` con PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- La inferencia de referencia usa decodificación greedy y `enable_thinking=False`, lo que reduce la latencia frente a modos de razonamiento extendido.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la información disponible. El propio autor compara únicamente el adaptador afinado frente a su modelo base en modo zero-shot y three-shot, con los resultados mostrados en la sección de benchmarks.

## Limitaciones y advertencias

- Solo asesoramiento: el adaptador no autentica llamantes, no verifica tokens RBAC ni ejecuta herramientas; las aplicaciones deben aplicar permisos, límites y aprobaciones humanas de forma determinista en código confiable.
- Ámbito sintético: entrenamiento y evaluación se generan a partir de plantillas de dominio con semilla (seis dominios de entrenamiento y tres OOD); los resultados sintéticos no garantizan comportamiento sin errores en producción.
- El autor declara explícitamente que el rendimiento sobre peticiones reales no está verificado.
- Riesgo de alucinación en la justificación de decisiones y en la interpretación de manifiestos de política; no se han medido tasas específicas.
- Cobertura lingüística limitada a inglés e hinglish; no hay soporte documentado para otros idiomas.
- Brecha de paridad hinglish no nula: -4,36 puntos en test_ood y +8,33 en adversarial, lo que implica diferencias de comportamiento entre idiomas.
- En el split adversarial, un 10 % de peticiones inyectadas supera el filtro (injected allow pass % = 90,00 en tuned), por lo que no debe ser la única defensa.
- Licencia Apache-2.0: permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene sus propios términos que deben revisarse.
- El adaptador depende de una revisión concreta del modelo base (851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a); usar otra revisión puede degradar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/beyondnothing01/policyguard-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos.
