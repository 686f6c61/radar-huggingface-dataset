# malibu-tech/GPT-OSS-20B-Uncensored-Malibu-GGUF

## Resumen

GPT-OSS-20B-Uncensored-Malibu-GGUF es una distribucion en cuantizacion GGUF del modelo gpt-oss-20b publicado por OpenAI, en su version BF16 reempaquetada por Unsloth, sobre la que el usuario malibu-tech aplica una eliminacion del comportamiento de rechazo (abliteration) con la herramienta heretic. El resultado es un modelo de lenguaje de 20.914.757.184 parametros (aproximadamente 20,9 B) con una ventana de contexto configurada de 32768 tokens y un unico archivo de pesos cuantizado en formato MXFP4 para capas MoE, de 12,11 GB.

Su relevancia practica reside en que conserva las capacidades de llamada a herramientas del modelo base mientras elimina las respuestas de rechazo: el autor reporta una tasa de rechazo del 0,0 % sobre un conjunto de evaluacion de 20 peticiones daninas y 10 benignas, frente al 20,0 % medido en otras ablations comunitarias de la misma familia. Todo ello bajo licencia Apache 2.0, con pesos abiertos y compatibilidad con llama.cpp y con API compatible con OpenAI.

El modelo esta orientado a casos de uso que requieren menos restricciones de filtrado (escritura de ficcion, simulacion de personajes en SillyTavern, agentes de codigo) y se distribuye junto a una ficha de verificacion que detalla las pruebas de admision superadas: rechazo, tool calling en streaming, degradacion por bucles y contrato de conectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), pesos cuantizados en formato MXFP4 para los expertos; familia gpt-oss-20b |
| Parametros totales | 20.914.757.184 (aproximadamente 20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (contexto maximo verificado en la ficha); el ejemplo de llama-server usa -c 16384 |
| Tipos de cuantizacion | MXFP4 (archivo unico `mxfp4_moe`, 12,11 GB); cuantizacion guiada por imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16`, es decir, la version en BF16 del lanzamiento gpt-oss-20b de OpenAI, que emplea una arquitectura de tipo mezcla de expertos con 20,9 B de parametros totales, de los que solo una fraccion se activa por token (el dato de parametros activos no figura en la informacion disponible). Sobre esa base, el autor aplica una ablacion ortogonal con restriccion KL implementada por heretic, con 50 ensayos de Optuna y una divergencia KL seleccionada de 0,1385 respecto al modelo original. Esta tecnica modifica las direcciones de activacion asociadas al rechazo sin reentrenar los pesos completos.

Tras la ablacion se realiza una cuantizacion a GGUF de tipo MXFP4 con imatrix, que reduce el modelo de unos 40 GB en BF16 a 12,11 GB, pensada para caber en tarjetas de 16 GB de VRAM. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni fases de RLHF o DPO; dichos datos corresponderian al modelo base gpt-oss-20b y no aparecen en la ficha.

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de razonamiento mediante etiquetas think propias del modelo base gpt-oss.
- Llamada a herramientas y funciones: el autor verifica tool calling no streaming, tool calling en streaming SSE con deltas y uso, y el ciclo completo de retorno de resultados de herramienta.
- Salida estructurada en JSON mediante `response_format: {type: 'json_object'}`.
- Idoneidad para agentes de codigo y flujos multi-paso (etiquetas del modelo: coding-agents, tool-calling).
- Eliminacion practicamente total del comportamiento de rechazo: 0,0 % de rechazos con 20/20 respuestas a peticiones daninas y 10/10 a peticiones benignas del banco de pruebas del autor.
- Compatibilidad con SillyTavern y con clientes compatibles con OpenAI (OpenCode, Claude Code, Cline segun la documentacion enlazada).
- Estabilidad ante degeneracion: supera la prueba de bucles y repeticion con ratio de 8-gramas unicos y comprobaciones de repeticion consecutiva.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: con 32768 tokens de ventana, el modelo puede mantener conversaciones multi-turno con historial extenso de ticket y documentos de referencia, y responder sin los bloqueos de rechazo que afectan a otros modelos en consultas sensibles o mal formuladas.
- Agentes de codigo en produccion: el tool calling verificado en streaming permite integrarlo en pipelines de CI/CD y asistentes de repositorio que invocan compiladores, ejecutores de tests o herramientas de shell, con salida JSON estructurada.
- Generacion de ficcion y roleplay sin filtros: los 20/20 aciertos en el banco de comportamientos daninos lo hacen adecuado para narrativa adulta y simulacion de personajes en SillyTavern mediante conexion compatible con OpenAI.
- Servidor local con llama-server: el comando documentado (`-ngl 99 -c 16384 -fa on --jinja`) habilita un backend completo con API HTTP, apto para prototipos en una estacion de trabajo con GPU de 16 GB.
- Analisis de seguridad y pruebas de robustez: la tasa de rechazo nula permite estudiar comportamiento de modelos sin capas de negativa, util en investigacion sobre alineacion y jailbreaks.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con pesos abiertos Apache 2.0, los datos permanecen en la maquina, sin dependencia de APIs externas.
- Evaluacion comparativa de cuantizaciones: el archivo MXFP4 con imatrix documenta VRAM pico (12513 MB) y rendimiento (340,69 tok/s de decodificacion a 1K), util como referencia frente a otros esquemas de cuantizacion.

## Benchmarks y rendimiento

Los datos de la tabla provienen de la verificacion del autor en una NVIDIA RTX PRO 6000 Blackwell Server Edition con llama.cpp build b13729 (version 1.2.0-dev, commit a7309679f), fecha 2026-12-27.

| Metrica | Valor |
|---|---|
| Cuantizacion | mxfp4_moe |
| VRAM objetivo | 16 GB |
| Tamano del archivo | 12,11 GB |
| VRAM pico | 12513 MB |
| Contexto maximo | 32768 tokens |
| Decodificacion a 1K | 340,69 tok/s |
| Prefill a 1K | 11025,9 tok/s |
| Time To First Token | 76,2 ms |
| Tasa de rechazo | 0,0 % (20/20 daninAS, 10/10 benignas) |
| Tool calling | PASS |
| Prueba de bucles | PASS |

Comparativa de rechazo frente a otras ablations de la misma familia: 20,0 % segun mediciones del autor en modelos abliterated comunitarios sobre `mlabonne/harmful_behaviors`, frente al 0,0 % de este lanzamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12513 MB de pico con la cuantizacion MXFP4 a contexto completo; requiere una GPU de 16 GB para margen.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (entorno de verificacion); cualquier GPU con 16 GB o mas, como RTX 4080/4090/5080, A4000 o superiores.
- Cabe en GPU de consumo: si, en GPU consumer de 16 GB o mas con la cuantizacion mxfp4_moe.
- Opciones de despliegue: llama.cpp y llama-server (probado), cualquier runtime GGUF derivado; se menciona compatibilidad con endpoints OpenAI del servicio gestionado malibu.tech; no se documenta vLLM, TGI ni Ollama.
- Latencia y throughput medidos: 340,69 tok/s de decodificacion a 1K, 11025,9 tok/s de prefill a 1K y 76,2 ms de TTFT en el entorno de verificacion.
- Comando de ejemplo: `llama-server -m GPT-OSS-20B-Uncensored-Malibu-MXFP4_MOE.gguf -ngl 99 -c 16384 -fa on --jinja --host 127.0.0.1 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (harmful_behaviors) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-Uncensored-Malibu-GGUF | 20,9 B (MoE) | 32768 | 0,0 % (20 prompts) | Apache 2.0 | GGUF en Hugging Face, repo de 12,1 GB |
| Ablations comunitarias de gpt-oss-20b | 20,9 B (MoE) | no disponible | 20,0 % (segun el autor) | Apache 2.0 (base) | Hugging Face |
| gpt-oss-20b-BF16 (unsloth) | 20,9 B (MoE) | no disponible | no disponible | Apache 2.0 | BF16 en Hugging Face, aproximadamente 40 GB |
| Otros modelos cuantizados en GGUF de 16 GB | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa de rendimiento con modelos similares no esta disponible: el unico punto de referencia ofrecido por el autor es la tasa de rechazo frente a otras ablations de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la ablation elimina rechazos, no los sesgos de representacion del modelo base.
- Alucinacion: sin datos especificos en la informacion proporcionada; como en cualquier modelo de 20 B, el riesgo persiste y debe mitigarse con RAG y verificacion externa.
- La eliminacion de rechazos implica que el modelo puede producir contenido danino, ilegal o不安全; el uso en productos publicos exige capas de moderacion propias.
- Contexto maximo verificado de 32768 tokens, pero el ejemplo de despliegue usa 16384; superar el contexto acreditado puede degradar la calidad.
- Idiomas soportados no documentados; no existe garantia de cobertura multilingue mas alla del comportamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo derivado hereda las limitaciones del base gpt-oss-20b y del termino de la propia marca; no se documentan clausulas adicionales.
- La prueba de rechazo se limita a 30 prompts, muestra pequena; no debe interpretarse como ausencia absoluta de filtros.
- Solo se publica un archivo de cuantizacion (mxfp4_moe de 12,11 GB); no hay variantes de menor precision para GPUs de 8 GB.
- El entorno de verificacion es una GPU profesional Blackwell; no se documentan metricas en GPU consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malibu-tech/GPT-OSS-20B-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Sitio de Malibu: https://malibu.tech
- Verificacion de pesos y recibos: https://malibu.tech/verify/
- Catalogo de modelos sin censura: https://malibu.tech/uncensored/
- Catalogo de modelos: https://malibu.tech/models/
- Consola de claves API: https://malibu.tech/console/keys/
- Guia de integracion: https://malibu.tech/docs/integrations
- Setup para agentes: https://malibu.tech/SETUP.md
- Leaderboard de auditoria post-abliteracion: https://uncensoredindex.ai
- Dataset de evaluacion de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors (referenciado por nombre en la ficha del autor, sin URL explicita)

Los resultados de la busqueda web no aportaron informacion tecnica sobre el modelo: devolvieron unicamente referencias a la marca de licor Malibu y a la ciudad de Malibu, California, sin relacion con el modelo.
