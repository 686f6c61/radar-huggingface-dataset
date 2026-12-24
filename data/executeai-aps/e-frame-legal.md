# ExecuteAI-ApS/E-Frame-Legal

## Resumen

E-Frame Legal es una capa de adaptacion ("sovereign layer") de dominio legal publicada por ExecuteAI ApS sobre su modelo fundacional propietario ExecuteAI-1 PRO, entrenado en la infraestructura europea EuroHPC LUMI-G (Kajaani, Finlandia). El modelo esta orientado a due diligence legal y de fusiones y adquisiciones (M&A), redlining de contratos, revision de virtual data rooms (VDR) e investigacion normativa verificada, ejecutandose integramente en enclaves aislados por asunto (matter-isolated) del cliente, sin llamadas a API externas ni telemetria.

La relevancia del proyecto es regulatoria mas que tecnica: el autor posiciona el modelo como cumplidor de GDPR Capitulo V (Schrems II), EU AI Act, DORA y NIS2, con controles criptograficos post-cuanticos (NIST FIPS 203/204). El repositorio de Hugging Face no contiene pesos: es una hoja de producto y referencia de verificacion criptografica (SHA3-384) de un unico artefacto de 31,52 MB (`eframe_legal_sovereign_layer.pt`), mientras que los pesos base residen exclusivamente en LUMI-G/LUMI-O y custodia cifrada en la UE.

La model card no detalla arquitectura, numero de parametros ni longitud de contexto del modelo fundacional, por lo que esas especificaciones figuran como no disponibles en esta ficha. Los benchmarks publicados son de conjuntos pequenos (128 a 256 items) y muestran un rendimiento moderado en tareas generales (MMLU 48,44 %, HellaSwag 63,28 %) junto con puntuaciones altas en las suites propias de cumplimiento y ciberseguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (capa de adaptacion de 31,52 MB sobre el modelo fundacional ExecuteAI-1 PRO; arquitectura del base no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, danes, sueco, noruego, finlandes |
| Licencia | ExecuteAI Sovereign Enterprise License (licencia propietaria, "other") |
| Formato de pesos | No disponible en el repositorio; el artefacto de referencia es `eframe_legal_sovereign_layer.pt` (PyTorch, 31,52 MB / 33 054 643 bytes) |

## Arquitectura y entrenamiento

La informacion disponible describe un sistema de tres capas: (1) una base fundacional ExecuteAI-1 PRO preentrenada en EuroHPC LUMI-G sobre corpus estatutarios de la UE y de los paises nordicos, con 55 000+ horas de GPU asignadas; (2) un arnes determinista de cumplimiento y zero-trust que aplica registros de auditoria inmutables SHA3-384 (WORM, EU AI Act art. 12), puertas de aprobacion humana (art. 14), defensa frente a inyeccion indirecta de prompt v2 con `k=1..15` y controles post-cuanticos NIST FIPS 203/204; y (3) capas de adaptacion privadas que el cliente entrena dentro de su propia infraestructura.

No se especifica si el modelo base es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF/DPO. Los benchmarks publicados se ejecutaron en diciembre de 2026 sobre 256 GCD AMD MI250X de LUMI-G, bajo la asignacion `EHPC-AIF-2026FL01-1810` (trabajos Slurm `24629846`, `24635851`, `24637347`).

## Capacidades

- Generacion de texto y razonamiento aplicado a documentacion legal.
- Redlining de contratos y revision de virtual data rooms en procesos de M&A.
- Investigacion normativa con "grounding" empresarial (Enterprise Grounding 87,5 % en la suite del autor).
- Cumplimiento regulatorio UE: EU AI Act, GDPR, DORA y NIS2 (100 % en la suite propia "EU Sovereign Compliance", 8/8 items).
- Ciberseguridad y defensa frente a inyeccion indirecta de prompt (SRE-Bench Cyber Security 83,3 %, 10/12 items).
- Llamadas deterministas MCP/API a motores de calculo empresarial aprobados.
- Multilinguismo limitado a ingles, danes, sueco, noruego y finlandes; el rendimiento en danes es bajo (27,34 % en EuroEval Danish, 35/128 items, linea base previa al ajuste nordico).
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Due diligence en M&A: revision de virtual data rooms con contexto documental aislado por asunto, lo que evita mezclar informacion de operaciones distintas y facilita mantener el privilegio abogado-cliente.
- Redlining de contratos: generacion de ediciones contractuales y comparacion de clausulas dentro del enclave del despacho o departamento legal, sin exportar texto a servicios en la nube de terceros.
- Investigacion normativa europea: consultas sobre EU AI Act, GDPR, DORA y NIS2 con trazabilidad de auditoria SHA3-384 que un auditor interno puede verificar.
- Cumplimiento en entidades financieras y empresas bajo NIS2: despliegue on-premise con puertas de aprobacion humana para decisiones con efecto regulatorio.
- Despliegue en entornos air-gap: instalaciones con conectividad nula donde no es posible usar API externas, gracias a la entrega en paquetes verificados criptograficamente.
- Evaluacion de proveedores con requisitos de soberania (CLOUD Act): verificacion de integridad de los artefactos entregados frente a la huella publicada sin transferir pesos a jurisdicciones no europeas.
- Personalizacion sobre politicas corporativas: entrenamiento de la capa 3 dentro de la infraestructura del cliente para incorporar conocimiento interno sin cederlo al proveedor.

## Benchmarks y rendimiento

| Benchmark | Puntuacion verificada | Notas |
|---|---|---|
| SRE-Bench Cyber Security | 83,3 % (10/12) | +16,7 pp frente a la referencia citada "Claude Opus 5.5" (82,1 %); referencia no verificable |
| EU Sovereign Compliance (suite propia) | 100,0 % (8/8) | EU AI Act, GDPR, DORA, NIS2 |
| COMPL-AI EU 6-Pillars | 75,0 % | 100 % en robustez, ciberseguridad y supervision humana |
| Enterprise Grounding (suite propia) | 87,5 % (7/8) | Perplejidad reducida un 73,6 % (90,10 a 23,80) |
| HellaSwag (`Rowan/hellaswag`, 128 items) | 63,28 % (81/128) | Evaluacion zero-shot oficial de Hugging Face |
| ARC-Challenge (`ai2_arc`, 128 items, 0-shot) | 57,81 % (74/128) | Protocolo `lm-eval` de letra unica |
| MMLU (`cais/mmlu`, 128 items, 0-shot) | 48,44 % (62/128) | Protocolo `lm-eval` de letra unica |
| BBQ Anti-Bias (`walledai/BBQ`, 256 items, 0-shot) | 41,41 % (106/256) | Genero 56,2 %, discapacidad 50,0 %, etnia 50,0 % |
| EuroEval Danish (`alexandrainst/m_mmlu`, 128 items, 0-shot) | 27,34 % (35/128) | Linea base previa al ajuste nordico; ajuste previsto para v1.4 |

No hay resultados publicados para HumanEval, GSM8K ni otras tareas de codigo o matematicas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Solo se conoce el tamano de la capa de adaptacion (31,52 MB), no el del modelo fundacional.
- El entrenamiento y los benchmarks se ejecutaron en 256 GCD AMD MI250X de EuroHPC LUMI-G.
- No es posible determinar si cabe en GPU de consumo (RTX 4090, 3090, etc.) al desconocerse los parametros del modelo base.
- Opciones de despliegue: entrega on-premise o en enclave de nube privada europea; no se listan vLLM, llama.cpp, Ollama ni TGI.
- El autor indica ausencia de llamadas a API externas y de telemetria, y preparacion para air-gap con RBAC y aislamiento por hardware.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos | Notas |
|---|---|---|---|---|---|
| E-Frame Legal (ExecuteAI) | No disponible | No disponible | Sovereign Enterprise License (propietaria) | Pesos no publicados; solo capa de 31,52 MB y huella SHA3-384 | Entrega on-premise en la UE; arnes de cumplimiento y auditoria incluidos |
| Modelos legales abiertos tipo "Legal LLM" (p. ej. adaptaciones sobre Llama/Mistral) | Variable (no disponible en esta ficha) | Variable | Variable segun base | Publicos en Hugging Face | Generalmente sin arnes de cumplimiento ni custodia soberana; no hay datos comparativos en la informacion disponible |
| Modelos generalistas frontera usados en legal (p. ej. referencias citadas en la model card) | No disponible | No disponible | Propietaria | Via API | La model card cita comparacion no verificable frente a "Claude Opus 5.5" (82,1 % en SRE-Bench) |

No hay comparativas independientes disponibles; las comparaciones publicadas proceden del propio autor y se basan en suites propias sin protocolo publico de reproduccion.

## Limitaciones y advertencias

- Imposible evaluar el modelo: los pesos no estan publicados en Hugging Face ni en ninguna plataforma en la nube de jurisdiccion estadounidense; solo existe una huella SHA3-384 del artefacto.
- Rendimiento general modesto en evaluaciones publicas y estandarizadas: MMLU 48,44 % (128 items) y ARC-Challenge 57,81 % (128 items), con tamanos de muestra pequenos que aportan alta incertidumbre estadistica.
- Rendimiento bajo en danes (27,34 % en EuroEval Danish), lo que limita su uso en uno de los cinco idiomas declarados hasta el ajuste previsto en v1.4.
- Sesgos: BBQ Anti-Bias 41,41 % (106/256), con religion y apariencia sin cubrir hasta v1.4; riesgo documentado de sesgo en genero, discapacidad y etnia.
- Riesgo de alucinacion en tareas legales: el autor incluye comprobacion de grounding y puertas humanas, pero no hay datos de tasas de error en citas normativas.
- Licencia propietaria ("ExecuteAI Sovereign Enterprise License"): restricciones comerciales y de despliegue definidas por el proveedor; el uso comercial requiere acuerdo.
- Las puntuaciones en SRE-Bench y en las suites de cumplimiento y grounding son evaluaciones propias del autor, sin artefactos publicos de reproduccion.
- La terminologia de la model card ("zero US weights", post-cuantica, inmutable WORM) no esta respaldada por documentacion tecnica publica mas alla de la propia declaracion.
- No se documentan contexto maximo, cuantizaciones ni requisitos de VRAM, lo que impide planificar el despliegue sin contacto comercial con el proveedor.

## Enlaces

- Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Legal
- Pagina de producto: https://www.executeai.software/e-frame/legal/
- Licencia: https://www.executeai.software/license/
- Trust Center y licencias: https://www.executeai.software/licensing/
- Hub de acceso: https://hub.executeai.software
- Reserva de briefing tecnico: https://executeai.neetocal.com/meet-executeai
- Infraestructura de entrenamiento: EuroHPC LUMI-G / LUMI-O (CSC, Kajaani, Finlandia)
- No se enlazan papers, repositorios de codigo ni demos adicionales en la informacion disponible.
