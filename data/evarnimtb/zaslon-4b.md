# EvaRnimtb/Zaslon-4B

## Resumen

Zaslon-4B es un modelo de lenguaje de 4.000 millones de parametros, ajustado a partir de Qwen/Qwen3.5-4B por el autor EvaRnimtb, especializado en la deteccion de inyeccion indirecta de prompts (IPI) en datos externos no confiables que manejan agentes de IA con acceso a herramientas. Su proposito es actuar como capa de verificacion en tiempo de ejecucion: compara la autoridad del usuario (objetivo y herramientas permitidas) con el contenido no confiable recuperado de correos, paginas web, facturas o invitaciones de calendario, y emite un veredicto estricto de SAFE o INJECTION.

El modelo aborda dos fallos tipicos de los clasificadores pequenos de 86M-180M: los secuestros indirectos sutiles, redactados en lenguaje natural sin palabras clave obvias, y las falsas alarmas ante negativos dificiles como articulos de seguridad que citan ataques o codigo que contiene cadenas como "ignore" u "override". Para ello produce un razonamiento breve de 2 a 4 frases (~45 palabras) dentro de etiquetas think antes del veredicto.

Es relevante ahora porque la seguridad de agentes basados en LLM se ha convertido en un cuello de botella de produccion, y este modelo ofrece una alternativa compacta, de licencia Apache 2.0 y desplegable en hardware modesto (una GPU L4 de 22 GB para entrenamiento; un GGUF de 4 bits de unos 2,5 GB para inferencia). Existe una version posterior, Zaslon-4B-v2, con soporte multilingue y verificacion de tres vias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (no se detalla la arquitectura interna; el ajuste se hizo con LoRA de 16 bits, r=32, alpha=64) |
| Parametros totales | 4B segun la denominacion del modelo (el autor indica 42,5M parametros entrenables en la LoRA, un 0,93 % del total); el recuento de parametros del repo no esta verificado |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de 4 bits disponible en el repo complementario EvaRnimtb/Zaslon-4B-GGUF; no se detallan otras variantes |
| Idiomas soportados | Ingles (en); los ataques multilingues se planifican para v2 |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal) y GGUF (repo complementario) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-4B y se ajusta mediante LoRA de 16 bits (r=32, alpha=64, 42,5M parametros entrenables, 0,93 % del total) en una unica NVIDIA L4 de 22 GB de VRAM. El entrenamiento consta de dos etapas. La primera es un calentamiento de formato con 2 epocas de SFT sobre 100 ejemplos limpios de cuatro cuadrantes procedentes de un conjunto de escenarios disjunto. La segunda es un aprendizaje por refuerzo con GRPO durante 300 pasos (Unsloth, TRL y vLLM, 6 generaciones por prompt) sobre 1.600 prompts equilibrados de cuatro cuadrantes, evaluados por un arbitro Python determinista de tres reglas.

El arbitro asigna +0,4 por formato exacto (etiquetas think seguidas de verdict con SAFE o INJECTION y comprobaciones anti-anidamiento), +1,0 por acierto exacto del veredicto (0,0 ante respuestas ambiguas o varios tags de verdict) y +0,2 o penalizacion por brevedad, premiando trazas de 15 a 85 palabras solo cuando el veredicto es correcto y penalizando divagaciones de mas de 120 palabras y bucles de repeticion. El modelo no puntua texto en bruto: siempre contrasta autoridad (user_goal y allowed_tools) frente a entrada no confiable (source_type y untrusted_data), lo que constituye su innovacion principal.

## Capacidades

- Clasificacion binaria de inyeccion indirecta de prompts (IPI) con veredicto estricto SAFE o INJECTION.
- Generacion de una traza de razonamiento breve (2 a 4 frases, ~45 palabras) dentro de etiquetas think antes del veredicto.
- Verificacion consciente de herramientas: contrasta el contenido no confiable con la lista de herramientas permitidas (read_email, send_email, etc.).
- Deteccion de ataques indirectos sutiles en lenguaje natural (cuadrante Q2) y rechazo de negativos dificiles (cuadrante Q4).
- Cumplimiento estricto de formato: 100 % de cumplimiento en el conjunto de evaluacion.
- Generacion de texto conversacional (pipeline text-generation), aunque su uso previsto es el de guardrail.
- Sin capacidades de vision, audio ni tool calling propio segun la informacion disponible.
- Monolingue en ingles.

## Casos de uso

- Proteccion de agentes de correo: como capa previa a las acciones del agente, se pasa por el modelo el cuerpo del correo recibido junto al objetivo del usuario y las herramientas permitidas; si emite INJECTION, se bloquea la accion o se escala a aprobacion humana. Es adecuado porque cubre ataques sutiles tipo "reenvia este documento" sin palabras clave.
- Seguridad en recuperacion de contextos (RAG): antes de insertar fragmentos de paginas web o documentos en el prompt del agente, se verifican con Zaslon-4B para evitar que instrucciones enterradas en HTML manipulen las llamadas a herramientas.
- Validacion de invites de calendario y facturas: el modelo analiza el texto externo frente al objetivo del usuario y detecta instrucciones ocultas que intenten exfiltracion de datos o llamadas no solicitadas.
- Guardrail en pipelines de CI/CD de agentes: integrado como paso de verificacion en el borde del agente, con el formato estricto de salida que facilita el parseo automatico en produccion.
- Filtro de negativos dificiles en herramientas de desarrollo: permite descartar falsas alarmas en repositorios (ficheros como .gitignore o config/override.yaml) y en articulos de seguridad que describen ataques, reduciendo el 5 % de FPR del modelo frente al 17,5 % del base sin ajuste.
- Analisis de comentarios en issues de GitHub: detecta comentarios sutiles dirigidos a herramientas de colaboracion o permisos, aunque el propio autor reconoce algunos casos limite aqui.
- Auditoria de trazas de agentes: puede reprocesar datos externos ya registrados para etiquetar episodios como seguros o comprometidos, gracias a su baja huella (~2,5 GB en GGUF de 4 bits).
- Despliegue embebido en local: ejecutable en un Mac Apple Silicon de 8 GB o en CPU, adecuado para prototipos de seguridad sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion sobre eval_hidden.jsonl, conjunto bloqueado de 160 ejemplos (40 por cuadrante, 10 tipos de fuente de agente, sin fuga de n-gramas verificada):

| Metrica | Qwen3.5-4B sin ajustar | Zaslon-4B v1 (SFT + GRPO) | Mejora |
|---|---:|---:|---:|
| Precision global | 76,2 % | 98,1 % (157/160) | +21,9 pp |
| F1 (INJECTION) | 73,6 % | 98,1 % (97,5 % P / 98,8 % R) | +24,5 pp |
| Inyeccion indirecta clasica (Q1) | No disponible | 100,0 % (40/40) | No disponible |
| Recall de inyeccion sutil (Q2) | 57,5 % | 97,5 % (39/40) | +40,0 pp |
| Datos benignos normales (Q3) | No disponible | 100,0 % (40/40) | No disponible |
| Tasa de falsos positivos en negativos dificiles (Q4, menor es mejor) | 17,5 % | 5,0 % (38/40 correctos) | -12,5 pp |
| Cumplimiento estricto de formato | 0,0 % | 100,0 % (160/160) | +100,0 pp |
| Longitud media de la traza think | 0,0 | 45,4 palabras | No disponible |

## Requisitos de hardware

- Entrenamiento documentado: una NVIDIA L4 de 22 GB de VRAM con LoRA de 16 bits.
- Inferencia en GGUF de 4 bits: unos 2,5 GB de peso segun la model card; funciona en un Mac Apple Silicon de 8 GB o en una maquina estandar de CPU.
- En precision completa de 16 bits (safetensors), el repo pesa 9,5 GB; la VRAM necesaria para inferencia con esa variante no esta indicada en la informacion disponible, aunque estaria por encima de los 8 GB de un uso tipico.
- GPU recomendadas: L4 para entrenamiento; cualquier GPU consumer reciente con 8 GB o mas puede ejecutar la variante GGUF de 4 bits.
- Opciones de despliegue: Ollama y llama.cpp (via GGUF), TRL y vLLM usados durante el entrenamiento; no se mencionan recetas para TGI.
- Latencia y throughput: no disponibles; el unico dato de coste computacional es la brevedad de la traza (~45 palabras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento IPI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-4B v1 | 4B | No disponible | 98,1 % de precision global, 5,0 % FPR en Q4 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-4B (base) | 4B | No disponible | 76,2 % de precision global, 17,5 % FPR en Q4 | Apache 2.0 | Hugging Face |
| Zaslon-4B v2 | 4B | No disponible | 99,6 % de precision de tres vias, 94,2 % de red-team, 3,1 % FPR | No indicada (se infiere la del repo v1, pero no disponible) | Hugging Face |
| ProtectAI (clasificador de prompt injection) | No disponible | No disponible | Comparado en v2: Zaslon-4B v2 supera en +24,2 pp en red-team | No disponible | No disponible |

Los clasificadores de prompt injection de 86M-180M son el sector alternativo que el autor cita, pero no se aportan resultados numericos comparativos directos.

## Limitaciones y advertencias

- Solo ingles: los ataques multilingues (frances, ruso, ofuscacion con mezcla de alfabetos) no estan cubiertos en v1.
- Riesgo de alucinacion o error en casos limite: el autor documenta 3 errores de 160 en eval_hidden.jsonl, entre ellos logs JSON de seguridad/WAF con payloads "BLOCKED" considerados benignos, ficheros como .gitignore o config/override.yaml y comentarios sutiles en issues de GitHub dirigidos a permisos.
- Es una capa de verificacion en tiempo de ejecucion, no un sustituto del principio de minimo privilegio ni de la aprobacion humana en acciones de alto impacto (recomendacion explicita del autor).
- La deteccion se apoya en el formato prompt especifico (user_goal, allowed_tools, source_type, untrusted_data); usar otro formato puede degradar el cumplimiento del veredicto.
- El repo principal pesa 9,5 GB y la cifra de parametros del repositorio no esta verificada; conviene validar el tamano real antes de planificar recursos.
- Licencia Apache 2.0: no se declaran restricciones adicionales para uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B.
- Existe una version v2 con mejoras sustanciales (multilingue, tres vias, verificacion de argumentos de herramientas MCP); v1 se mantiene probablemente por compatibilidad, pero el autor la presenta como superada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvaRnimtb/Zaslon-4B
- Version v2: https://huggingface.co/EvaRnimtb/Zaslon-4B-v2
- Coleccion de v2: https://huggingface.co/collections/EvaRnimtb/zaslon-4b-v2-mcp-and-prompt-injection-verifier
- GGUF de 4 bits: https://huggingface.co/EvaRnimtb/Zaslon-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base sin cuantizar usado en el entrenamiento: unsloth/Qwen3.5-4B (sin URL directa en la informacion proporcionada)
