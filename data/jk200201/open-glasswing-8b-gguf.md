# jk200201/open-glasswing-8b-GGUF

## Resumen

Open-Glasswing-8B GGUF es la distribucion cuantizada en formato GGUF del modelo `jk200201/open-glasswing-8b`, un modelo afinado para tareas defensivas de ciberseguridad: analisis de vulnerabilidades CVE y generacion automatica de parches sobre codigo. El autor indica que fue destilado a partir de trayectorias RL de "Inkling 2 Small" aplicadas sobre Qwen3-8B, lo que situa la arquitectura base en la familia Qwen3 y el tamano en 8.190.735.360 parametros totales segun los metadatos del Hub.

Su relevancia practica es que permite ejecutar auditorias de seguridad de forma completamente offline sobre repositorios privados, integrandose con Ollama y llama.cpp mediante una CLI (`open-glasswing`) que apunta a un endpoint local compatible con OpenAI. El repo ocupa 13,7 GB e incluye dos cuantizaciones: Q4_K_M (~5 GB) para equipos de 8-16 GB de RAM y Q8_0 (~8,7 GB) para maquinas de 16+ GB.

La ficha se publica bajo licencia Apache 2.0, aunque el repositorio es reciente (creado el 2026-12-30) y no registra descargas ni valoraciones, por lo que no hay evidencia publica de calidad ni benchmarks verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3 (modelo base `jk200201/open-glasswing-8b`, afinado sobre Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (~5,0 GB) y Q8_0 (~8,7 GB) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del checkpoint original. El unico dato tecnico disponible es que el modelo deriva de Qwen3-8B (arquitectura transformer densa de 8.190.735.360 parametros) y que el autor lo describe como un "auto-parcher" CVE y de seguridad multi-turno estrictamente defensivo, destilado a partir de trayectorias RL de "Inkling 2 Small" sobre dicho modelo base. No se publican detalles sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas de atencion o decodificacion.

El repositorio objeto de esta ficha consiste exclusivamente en los pesos convertidos a GGUF y cuantizados en dos variantes (Q4_K_M y Q8_0), lo que permite usarlo con llama.cpp y con Ollama sin GPU dedicada en maquinas de 8 GB o mas de RAM en el caso de Q4_K_M.

## Capacidades

- Generacion de texto orientada a analisis de vulnerabilidades CVE y audicion de codigo.
- Generacion automatica de parches ("auto-patcher") para vulnerabilidades detectadas, segun la descripcion del autor.
- Conversaciones multi-turno (el metadata del repo indica `conversational` y el autor describe el modelo como multi-turno).
- Uso en modo offline: la CLI `open-glasswing` puede apuntar a un servidor local compatible con la API de OpenAI (`--base-url http://localhost:11434/v1`).
- Compatibilidad con endpoints (`endpoints_compatible` en tags) y uso directo desde Ollama mediante `ollama run`.
- No hay informacion disponible sobre soporte de tool calling, agentes, capacidades multilingues, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Auditoria local de repositorios privados: la CLI `open-glasswing scan ./my-private-repo --base-url http://localhost:11434/v1` ejecuta un escaneo de seguridad completo sin enviar codigo a servicios externos, lo que lo hace adecuado para entornos con requisitos de confidencialidad estrictos.
- Revision de codigo en CI/CD: integrando el modelo en un servicio local con Ollama, se puede lanzar el escaneo como paso de un pipeline y detener fusiones ante hallazgos CVE.
- Analisis de dependencias con vulnerabilidades conocidas: el modelo puede recibir fragmentos de codigo y descriptores CVE para explicar el vector de ataque y proponer un parche.
- Formacion y soporte a desarrolladores: un asistente multi-turno integrado en el entorno local permite explicar vulnerabilidades y discutir correcciones sin depender de servicios en la nube.
- Equipos con portatiles de recursos limitados: la variante Q4_K_M (~5 GB) puede ejecutarse en MacBook M1-M4 o portatiles Linux/Windows con 8-16 GB de RAM, habitualmente sin GPU dedicada.
- Prototipado de herramientas de seguridad: el endpoint compatible con OpenAI que expone Ollama permite conectar frameworks que ya hablan ese protocolo sin escribir adaptadores.
- Anonimizacion y analisis de muestras de codigo: al ser offline, se pueden analizar repositorios propietarios sin riesgo de filtracion.
- Revision en maquinas aisladas (air-gapped): al no requerir conexion de red, encaja en laboratorios sin acceso a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, SWE-bench ni evaluaciones especificas de deteccion de CVE, y el repo no registra descargas ni valoraciones que permitan inferir rendimiento.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: aproximadamente 5,0 GB de archivo, comodo en equipos con 8-16 GB de RAM (segun recomendacion del autor: MacBook M1/M2/M3/M4, Linux y Windows).
- VRAM/RAM para Q8_0: aproximadamente 8,7 GB de archivo, recomendado para maquinas con 16 GB o mas de RAM.
- GPU consumer: no hay datos del autor sobre soporte GPU especifico. Por tamano, Q4_K_M es ejecutable en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060/4060 de 8 GB), aunque el autor enfatiza el uso en CPU.
- GPU de datacenter (A100, H100): no disponible como escenario documentado; el modelo cabe ampliamente, pero no hay mediciones publicadas.
- Despliegue: llama.cpp y Ollama (verificado en la model card); al exponer `localhost:11434/v1` es compatible con clientes que hablan la API de OpenAI. No hay informacion sobre vLLM o TGI para esta distribucion GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-Glasswing-8B GGUF | 8,19 mil millones | no disponible | no disponible | Apache 2.0 | GGUF Q4_K_M y Q8_0 en Hugging Face |
| Qwen3-8B (base) | ~8,2 mil millones | no disponible en esta ficha | no disponible en esta ficha | permisiva (familia Qwen) | ampliamente disponible en Hugging Face |
| Alternativas especializadas en seguridad de tamano 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de alternativas documentadas con las que comparar de forma cuantitativa; las unicas referencias seguras son el modelo base Qwen3-8B y el origen descrito ("Inkling 2 Small"), del cual no hay ficha proporcionada.

## Limitaciones y advertencias

- La ficha se ha redactado con informacion minima: no hay metricas de calidad, contexto, idiomas ni evaluaciones de seguridad publicadas.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-30; no existe evidencia externa de su rendimiento o correccion.
- Un modelo generador de parches puede producir correcciones plausibles pero incorrectas; conviene validar cada parche con pruebas automaticas y revision humana antes de aplicarlo.
- La descripcion de "estrictamente defensivo" es una afirmacion del autor y no esta verificada por terceros; en tareas de ciberseguridad ofensiva podria no comportarse como espera el autor.
- No hay datos sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto; cualquier uso en produccion deberia acompanarse de pruebas.
- Aunque la licencia es Apache 2.0, el modelo base y el proceso de destilacion podrian imponer condiciones adicionales que no se documentan en esta model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jk200201/open-glasswing-8b-GGUF
- Modelo base: https://huggingface.co/jk200201/open-glasswing-8b
- Paquete CLI mencionado en la model card (`open-glasswing`): no se proporciona URL; solo la orden `pip install open-glasswing`.
