# milkgreenteabest/lobster

## Resumen
LOBSTER (Legal Ordered BE States for Timed Electron Redistribution) es un modelo de predicción de mecanismos de reacción orgánica desarrollado como proyecto final del curso de Data Mining and Applications (DMA) del departamento CSIE de la Universidad Nacional de Taiwán (NTU). El modelo recibe la matriz bond-electron (BE) de una molécula de partida y genera de forma autorregresiva la secuencia completa de pasos elementales que constituye un mecanismo de reacción, decidiendo por sí mismo cuándo detenerse.

Su rasgo diferencial frente a modelos como FlowER (que opera sobre matrices BE continuas) es que cada estado intermedio producido es un estado discreto sobre matrices BE enteras, por lo que todas las trayectorias generadas pasan las comprobaciones de validez química (valencias, cargas formales y sanitización con RDKit): 0 estados inválidos sobre 62.439 con la máscara de legalidad activada. El mecanismo de parada se modela con Generator Matching, aprendiendo una tasa de salto R = E[K − m | x, t] que estima cuántos pasos quedan en la reacción.

El modelo está orientado a química computacional (predicción de reacción y de mecanismos de reacción) con una arquitectura transformer de tipo FlowER AttnEncoderXL de 256 dimensiones de embedding y 12 capas, entrenado durante 200.000 pasos sobre el split público de FlowER. El checkpoint principal `gm_path_v1/model_best.pt` ocupa 64 MB, lo que lo hace desplegable en CPU para inferencia puntual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (trunk FlowER AttnEncoderXL), 12 capas, 32 cabezas de atención, FFN de 2048 |
| Parametros totales | no disponible (checkpoint de 64 MB en fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_slots = 12; vocabulario de 203 shapes + STOP) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en química, no en lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); 0,1 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

LOBSTER emplea como trunk el FlowER AttnEncoderXL con `emb_dim` = 256, 12 capas, 32 cabezas de atención y una capa FFN de 2048. El espacio de acciones se define mediante un vocabulario de 203 "shapes" (patrones de ΔB independientes del elemento, como el patrón de S_N2 `m3 [-2 +2 +0 | +0 -2 | +2]`, que representa el 75 % de los datos de entrenamiento) más un token STOP. La probabilidad de un paso se descompone como p(shape) × p(átomos | shape), con un pointer head que selecciona los átomos sobre los que se aplica el shape. El modelo incorpora una máscara de legalidad basada en tablas de valencias y cargas formales, y una rate head entrenada con Generator Matching para estimar la tasa de salto y decidir cuándo parar.

El entrenamiento se realizó durante 200.000 pasos sobre el split público de FlowER, con hidrógenos como nodos explícitos y preprocesado restringido a elementos orgánicos (C, H, N, O, S, P, F, Cl, Br, I), sin radicales, sin extremos ilegales y con compuestos aromáticos descartados (`drop_aromatic = True`). Esta restricción descarta aproximadamente el 49 % de las líneas originales del dataset, de las cuales alrededor del 40 % serían recuperables según el autor. El modelo se entrenó con dos variantes de control (sin rate head y con eje temporal limitado a un paso) cuyos pesos no se conservan.

## Capacidades
- Generación de mecanismos de reacción completos a partir de la matriz BE de una molécula de partida: predice secuencia de pasos elementales y producto final.
- Predicción de paso elemental individual mediante la factorización shape × átomos.
- Decisión autónoma de parada mediante una rate head de Generator Matching.
- Garantía de legalidad química en cada paso intermedio (0 / 62.439 estados inválidos con máscara activa; 100 % de pasos legales).
- No es un modelo de lenguaje: no genera texto ni código ni responde a instrucciones en lenguaje natural.
- No soporta tool calling, function calling ni razonamiento agéntico genérico.
- Sin capacidades multilingües, de visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Búsqueda de rutas sintéticas asistida por ordenador: dado un material de partida y un objetivo, LOBSTER propone mecanismos intermedios químicamente válidos que pueden cribarse antes de síntesis de laboratorio.
- Cinética y modelado mecanístico: la rate head proporciona una estimación del número de pasos restantes (aunque sesgada en mecanismos largos), utilizable como señal para priorizar mecanismos cortos en estudios cinéticos.
- Cribado de mecanismos plausibles en bases de datos de reacciones: ejecutar `dfm.eval_pathway` sobre subconjuntos grandes (el propio autor lo hace sobre 808 pasos / 94 mecanismos) para obtener `pathway top-1` y `product top-1` y filtrar rutas.
- Análisis de reacciones de sustitución nucleofílica: el dominio de entrenamiento está dominado por shapes S_N2, lo que convierte al modelo en candidato para predecir pasos de sustitución en moléculas orgánicas sencillas.
- Traslado de un mecanismo a una librería de química computacional como RDKit: cada estado intermedio generado es un molde sanitizable, por lo que puede postprocesarse y almacenarse en SMILES o SDF sin depuración manual.
- Verificación cruzada frente a modelos de referencia: el modelo puede usarse como contraste frente a FlowER y otros predictores de reacción para detectar discrepancias en la secuencia de intermedios.
- Prototipado y docencia experimental: el bajo tamaño del checkpoint (64 MB) permite cargarlo en un portátil y ejecutar el comando de evaluación sobre subconjuntos pequeños sin GPU.

## Benchmarks y rendimiento

| Metrica | LOBSTER (`jump_thr`) | FlowER (filter) |
|---|---:|---:|
| `pathway top-1` (evaluación libre) | 92,6 % | no disponible |
| `product top-1` (evaluación libre) | 94,7 % | no disponible |
| Proporción de trayectorias correctas (media frente al root) | 88,2 % | 80,7 % |
| Longitud media generada (verdad 4,81) | 4,94 | 4,73 |
| Exact-pathway samples vs FlowER | +7,5 pt (IC bootstrap 95 %: [+2,3; +12,5]) | — |
| Estados inválidos con máscara de legalidad | 0 / 62.439 | no disponible |
| Estados inválidos sin máscara | 380 / 62.416 | no disponible |
| Tasa de pasos legales con máscara | 100 % | no disponible |
| Tasa de pasos legales sin máscara | 99,39 % | no disponible |

Subconjunto de evaluación: `test_seq200_seed0_org_nr` (808 pasos, 94 mecanismos, orgánico sin radicales). Los resultados de NPF (arXiv 2610.08750) no se incluyen en la comparación porque su métrica de mecanismo es *teacher-forced*, no de generación libre; FlowER tampoco publica resultados agregados de libre generación.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El checkpoint ocupa 64 MB en PyTorch; un modelo dense de esta envergadura (emb_dim 256, 12 capas) puede cargarse en CPU y ejecutarse en GPU de cualquier gama con holgura.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es adecuada. Una RTX 4090, A100 o H100 está sobredimensionada para un solo checkpoint, pero útil para muestrear en paralelo (`--n-samples 64`).
- Cabe en GPU de consumo: previsiblemente sí en cualquier tarjeta moderna, incluida gama integrada; el repositorio no proporciona requisitos mínimos explícitos.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `DFMModel`) y el script `python -m dfm.eval_pathway`. No consta soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un LLM con pesos en formato GGUF o safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Pertenece a | Parámetros | Contexto / pasos | Evaluación libre | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LOBSTER | Química, mecanismos de reacción | no disponible (checkpoint 64 MB) | `max_slots` = 12; 203 shapes + STOP | `pathway top-1` 92,6 %; `product top-1` 94,7 % | MIT | Pesos de `gm_path_v1` en Hugging Face |
| FlowER | Química, mecanismos sobre matrices BE continuas | no disponible | no disponible | 80,7 % trayectorias correctas (comparación en la model card) | no disponible en la información | no disponible en la información |
| NPF (arXiv 2610.08750) | Química, predicción de mecanismos | no disponible | no disponible | Solo métricas teacher-forced | no disponible | no disponible |

Nota: la propia model card advierte de que las cifras de FlowER y NPF no son directamente comparables: NPF usa evaluación *teacher-forced* y FlowER no publica resultados de libre generación. LOBSTER solo entrena con aproximadamente la mitad de los datos (`elements="organic"`), lo que limita la comparabilidad bruta.

## Limitaciones y advertencias
- Sesgo de dominio: el entrenamiento se restringió a elementos orgánicos (C, H, N, O, S, P, F, Cl, Br, I), sin radicales, sin extremos ilegales y descartando aromáticos (`drop_aromatic = True`). Esto excluye bastantes reacciones.
- Radiales y compuestos aromáticos: no se procesan; el evaluador acusa 49 % de líneas descartadas, de las que alrededor del 40 % podrían recuperarse en trabajo futuro.
- Rate head sesgada en mecanismos largos: el bias a t = 0 es −1,31, lo que provoca subestimación del número de pasos restantes en cadenas extensas.
- Valencias limitadas a tabla: la legalidad depende de una tabla de valencias y cargas formales, no derivada de primeros principios; los elementos fuera de la tabla no tienen garantía de corrección.
- Riesgo crítico: el modelo no distingue "producto correcto con mecanismo incorrecto". Al recibir un mecanismo de radicales, LOBSTER no rechaza la consulta: genera una ruta iónica de electrones pares que alcanza el mismo producto, pasa todas las comprobaciones de legalidad y puede puntuar alto en `product top-1`. Solo `pathway top-1` revela el error, y únicamente si se dispone de la respuesta mecanística correcta.
- No maneja estereoquímica: la representación BE no incluye información estereoquímica.
- Uso comercial: la licencia MIT permite uso comercial con atribución, pero los cirios de calidad scientifica anteriores aconsejan supervisión humana en aplicaciones químicas con consecuencias reales.
- Riesgo de alucinación: no aplica al tratarse de un modelo generativo de estructuras y no de lenguaje; el equivalente es la producción de trayectorias plausibles pero mecanicamente falsas.

## Enlaces
- Hugging Face: https://huggingface.co/milkgreenteabest/lobster
- Repositorio GitHub: https://github.com/oliiiiiiiiii/dma-final
- Documentación de rutas futuras: `docs/next_routes.md` dentro del repositorio
- Configuración de reproducción: `docs/setup.md` dentro del repositorio
- Paper de NPF citado en la model card: arXiv 2610.08750
- Paper de FlowER: no disponible en la información proporcionada
