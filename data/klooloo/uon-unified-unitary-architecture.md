# klooloo/Uon-Unified-Unitary-Architecture

## Resumen
Uon & Spinor-Muon es un marco arquitectonico de investigacion publicado bajo el identificador klooloo/Uon-Unified-Unitary-Architecture, orientado a la computacion neuronal sobre grupos de Lie unitarios compactos. El autor, Kevin Lewis (klooloo), propone sustituir los operadores de matriz euclideos sin restriccion de los transformers por operadores en U(N) con numero de condicion igual a 1, con el objetivo de reducir el coste de memoria e inferencia. El repositorio, de 0,0 GB y creado el 29 de diciembre de 2026, funciona como punto de agregacion (hub) del marco, de su whitepaper y de los pesos derivados.

El entrenamiento se plantea en dos vias: la via 1 (Spinor-Muon) aplica adaptadores unitarios a la derecha sobre modelos preentrenados como Llama-3.2-3B-Instruct o variantes de 24B, mientras que la via 2 (Uon) construye modelos nativos completamente unitarios ejecutados en Apple Silicon (M1 de 8 GB) y en A100-80GB. La relevancia del marco es principalmente de investigacion: propone una pila de seis capas que cubre embedding, pesos rapidos, cuantizacion E8, un motor de razonamiento con cavidad Kerr y un esquema de aprendizaje sin autograd.

El repositorio no contiene pesos propios ni una pipeline declarada (no disponible); su valor practico reside en la metologia documentada, las pruebas de la implementacion publicadas en GitLab (53/53) y los artefactos publicados por el autor en repositorios separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operadores unitarios en U(N) sobre grupos de Lie: bloques U(128)^K con incrustacion en SO(256)^K, redes reversibles, estado rapido como reflexion compleja en disco cartesiano, geometria E8 |
| Parametros totales | No disponible en el repositorio; los adaptadores publicados sobre Llama-3.2-3B-Instruct suman 432 bloques (27 MB en FP16); en la via Uon los pesos nativos alcanzan hasta 24,0B en 4,47 GB segun el whitepaper |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma general; la via nativa se cita con un techo de inferencia de 4,19M tokens en un M1 de 8 GB |
| Tipos de cuantizacion | Codificacion E8-LM4 exacta a 1,5000 bits por peso, NS-POCS7 tipo GEMM puro y un demonio de 68 bytes; 1,90 bits efectivos por peso en la pila completa |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptadores y peso fusionado en BF16/FP16; versiones en 4 bits para MLX (Apple Silicon); el repositorio principal no contiene pesos |

## Arquitectura y entrenamiento
El marco sustituye las matrices euclideas por operadores sobre grupos de Lie unitarios compactos, de modo que el numero de condicion es identicamente 1. Los adaptadores se parametrizan como W = W0 U con U en U(128)^K, lo que preserva los valores singulares de la matriz original. Para el estado recurrente se emplea una reflexion compleja R(k, lambda) = I - (1 - lambda) k k^H, con coste O(d) y sin cache KV clasico (32 KB por capa en SIMD-32). El embedding nativo usa emparejamientos espectrales y un doble tejido de matrices, y el almacenamiento combina una codificacion E8-LM4 a 1,5000 bits por peso con una cache de malla.

El entrenamiento de los adaptadores se realiza con optimizacion riemanniana de tipo Polar Muon en FP16, con un sobrecoste de paso del 6,66 % en A100 para el modelo de 3B y del 1,4 % para 24B; una vez fusionados fuera de linea, el coste de decodificacion es del 0,0 %. El autor reporta que cartuchos de Codigo y Matematicas entrenados de forma independiente sin replay presentan una ortogonalidad espontanea de 89,49 grados (coseno de Frobenius medio de 0,00885), y que su fusion geodesica mediante U_merge = exp(alpha_c Omega_c + alpha_m Omega_m) requiere menos de 2 segundos sin datos. La capa de aprendizaje propuesta elimina el autograd y reduce la cinta de activaciones a O(1) por capa, con una reduccion reportada del 64 % de VRAM de activaciones.

## Capacidades
- Generacion de texto y razonamiento en modelos preentrenados Llama-3.2 cuando se aplican los adaptadores unitarios publicados.
- Adaptacion multi-habilidad por composicion geodesica de cartuchos U(128): el autor reporta mejoras simultaneas en MBPP-500 y GSM8K-1319 frente a los especialistas individuales.
- Codigo: la via Spinor-Muon evalua MBPP-500 pass@1, con 41,20 % frente al 30,00 % de la base en el cartucho de codigo de 10.000 pasos.
- Matematicas: evaluacion en GSM8K-1319 en modo Flex y Strict.
- Mecanismo de razonamiento autonomo en la via nativa Uon: cavidad Kerr de anillos chi2 y chi3 siempre activa, aritmetica p-adica y de Bruhat-Tits, y un cristal E8 de 6.152 bytes para deduccion multi-salto (91,94 % en saltos de profundidad 4 sobre S5).
- Soporte de tool calling y de agentes: no disponible en la documentacion del repositorio.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso
- Investigacion sobre optimizacion riemanniana: sirve como referencia metodologica para entrenar adaptadores en grupos unitarios con Polar Muon y fusionarlos por su algebra de Lie, reproduciendo el procedimiento con el codigo de GitLab (53/53 tests).
- Composicion de especialistas sin datos de replay: fusionar cartuchos de codigo y matematicas en menos de 2 segundos para obtener un unico modelo que conserva ambas habilidades, practico en entornos donde no se dispone de datos de mezcla.
- Despliegue en Apple Silicon con memoria limitada: la pila de cuantizacion E8-LM4 a 1,90 bits efectivos por peso permite plantear modelos con miles de millones de parametros en un M1 de 8 GB (24,0B en 4,47 GB segun el whitepaper), util para prototipado local.
- Inferencia con contexto muy largo: el estado rapido como reflexion compleja evita la cache KV clasica (32 KB por capa) y habilita ventanas de hasta 4,19M tokens segun el autor, aplicable a tareas de documentacion extensa.
- Entrenamiento con VRAM reducida: el esquema sin autograd con cinta de activaciones O(1) por capa reporta un 4,31 de PPL por debajo del enfoque con mx.grad usando un 3x menos de RAM de activaciones, adecuado para laboratorios con presupuestos de GPU limitados.
- Evaluacion comparativa de ortogonalidad de representaciones: los invariantes publicados (ortogonalidad de 89,49 grados, cancelacion de gauge de 1,09e-7, anisotropia de Parseval 48x-74x) permiten usarse como banco de pruebas para estudiar geometria en redes neuronales.
- Servicio de inferencia sin sobrecoste: la fusion fuera de linea de los adaptadores (W_merged = W0 U) elimina el coste de decodificacion, por lo que el modelo fusionado se puede servir con las mismas herramientas que el modelo base.

## Benchmarks y rendimiento
Resultados reportados por el autor para la via Spinor-Muon sobre Llama-3.2-3B-Instruct (A100-80GB, 0 % de replay):

| Modelo o cartucho | MBPP-500 pass@1 | MBPP NLL | GSM8K-1319 Flex | GSM8K-1319 Strict | MMLU 14K |
|---|---|---|---|---|---|
| Base (Llama-3.2-3B-Instruct W0) | 30,00 % (150/500) | 1,2622 | 65,28 % (861) | 63,23 % (834) | 61,49 % (0,9900) |
| LoRA (r=16) + AdamW Code-10k | 41,20 % (206/500) | 0,8080 | 57,01 % (752) | 30,10 % (834) | 61,08 % (0,9755) |

Otros invariantes citados en el whitepaper para la pila nativa Uon:

| Metrica | Valor reportado |
|---|---|
| Unitaridad tras 16 pasos | 3,16e-7 |
| Deriva de contexto a 16x | +0,65 % |
| Descomposicion inversa en 64 capas | 1,17e-6 |
| SQNR zero-shot U(1024) | 14,76 dB |
| Deduccion S5 de profundidad 4 | 91,94 % (frente a 24,27 % en un solo paso) |
| Autosimetria tras 10.209 pings en 5 cristales | 0,99741 |

La fila completa del cartucho de codigo trimestral y los resultados del cartucho de matematicas no estan disponibles en el extracto proporcionado; los datos de la comparativa con LoRA corresponden solo al cartucho de codigo. No hay resultados de benchmarks independientes no publicados por el autor.

## Requisitos de hardware
- Adaptadores Spinor-Muon sobre Llama-3.2-3B-Instruct: 27 MB en FP16 empaquetado; 70 MB para el caso de 24B. Cabe en cualquier GPU consumer con espacio para el modelo base.
- Entrenamiento de los adaptadores: sobrecoste de paso del 6,66 % en A100 para 3B y del 1,4 % para 24B, con Polar Muon en FP16 a un solo buffer.
- Via nativa Uon: ejecucion verificada en Apple Silicon M1 de 8 GB y en A100-80GB; el whitepaper cita 24,0B parametros en 4,47 GB en un M1 de 8 GB.
- Cuantizacion para consumidores: versiones de 4 bits para MLX (1,7 GB para el modelo de 3B) disponibles en el repositorio enlazado.
- Despliegue: la libreria utilizada es MLX (Apple Silicon). No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reporta un 0,0 % de sobrecoste de decodificacion tras la fusion fuera de linea; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uon & Spinor-Muon (klooloo) | 432 bloques U(128) sobre base de 3B; hasta 24,0B nativos | 4,19M tokens (via nativa) | Sobre Llama-3.2-3B-Instruct: MBPP-500 41,20 %, GSM8K Strict 63,23 % | Apache-2.0 | Codigo en GitLab, whitepaper en HF |
| LoRA + AdamW sobre Llama-3.2-3B-Instruct | 160K datos de entrenamiento (r=16) | Igual al base | MBPP-500 41,20 %, GSM8K Strict 30,10 %, MMLU 61,08 % | Apache-2.0 (base Llama 3.2) | PEFT / HF |
| Llama-3.2-3B-Instruct (base) | 3,2B | Igual al base | MBPP-500 30,00 %, GSM8K Strict 63,23 %, MMLU 61,49 % | Licencia Llama 3.2 | Hugging Face |

No se identifican en la informacion proporcionada alternativas independientes de arquitectura unitaria comparables; la comparativa se limita al modelo base y a LoRA, ambos reportados en el propio whitepaper.

## Limitaciones y advertencias
- Repositorio sin pesos ni pipeline: el espacio de Hugging Face ocupa 0,0 GB, tiene 0 descargas y 0 likes; los artefactos distribuibles estan en repositorios enlazados, no en este.
- Resultados auto-publicados: las cifras de benchmarks y los invariantes (unitaridad, derivas, SQNR) provienen del whitepaper del autor; no se aportan evaluaciones independientes ni revision por pares.
- Tabla de resultados incompleta en el extracto disponible: la fila del cartucho de codigo trimestral esta truncada y no se muestran los resultados del cartucho de matematicas, por lo que no se puede verificar la afirmacion de superioridad simultanea.
- Sin evaluacion multilingual, de tool calling ni de vision: no hay datos para descartar fallos en esos dominios.
- Dependencia de Apple Silicon: la libreria MLX limita el despliegue fuera de esa plataforma; no se documentan integraciones con servidores de inferencia estandar.
- Riesgo de alucinacion y sesgos: no evaluados en la documentacion disponible; no hay estudios de seguridad ni alineacion (RLHF/DPO) para la via nativa.
- Restricciones de licencia: el marco se publica como Apache-2.0, pero los modelos base sobre los que se aplican los adaptadores (Llama 3.2) imponen sus propias condiciones, no cubiertas por la licencia del adaptador.
- Modelo de investigacion: no hay garantias de estabilidad, soporte ni mantenimiento continuo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/klooloo/Uon-Unified-Unitary-Architecture
- Whitepaper (PDF en Hugging Face): https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k/resolve/main/Uon_SpinorMuon_Unified_Architecture.pdf
- Codigo fuente y tests en GitLab: https://gitlab.com/klooloo-group/spinor-muon
- Whitepaper (PDF en GitLab): https://gitlab.com/klooloo-group/spinor-muon/-/blob/main/paper/Uon_SpinorMuon_Unified_Architecture.pdf
- Pesos ajustados BF16 de Llama-3.2-3B U(128) Spinor-Muon: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k
- Pesos en 4 bits para Apple Silicon MLX: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit
