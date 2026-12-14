# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc` es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 (publicado bajo el perfil de Hugging Face del mismo nombre). No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar, formulado desde la mecánica lagrangiana y entrenado sobre OpenWebText. Emplea una arquitectura sin atención (attention-free), con inferencia de memoria constante, y pertenece a la tercera generación ("Gen 3") de una escalera de ablaciones pre-registrada denominada "semsimula ladder".

La relevancia de esta ficha es metodológica más que de producto: el modelo forma parte de un estudio controlado donde todas las variantes ven exactamente el mismo presupuesto de tokens (532.480.000), el mismo corpus, tokenizador y lotes de validación. La variante aquí descrita ("conservative-only, live gradients") alcanza una perplejidad de validación de 57,76 en OpenWebText (bloque 512), lo que supone una mejora del 34,3 % respecto a su gemelo de Gen 2 con el mismo pase forward. La dimensión del modelo es d384 (ancho oculto de 384), con dos niveles (L=2) y sin el mecanismo de registro de Fock.

El modelo no está pensado para uso en producción ni para aplicaciones de usuario final: es un artefacto de investigación sobre dinámicas conservativas y convenciones de gradiente en modelos de lenguaje no transformer. Su licencia CC-BY-4.0 permite reutilización con atribución, pero su valor práctico es acotado fuera del contexto del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (scalar-potential, lagrangian mechanics), sin atencion, no transformer |
| Parametros totales | no disponible (dimension d384, L=2; el repo pesa 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sustituye la atencion por un formalismo de potencial escalar conservativo: la fuerza sobre cada token es el gradiente de Vθ(ξ, h) + Vφ en las coordenadas propias del token, con el contexto fijo. Los canales ξ (contexto) y Vφ (pares) aportan la interaccion entre tokens. La inferencia es de memoria constante, una propiedad derivada de la ausencia de atencion cuadratica. El nombre incluye "anisotropic-gaussian-potential", "cfc" y "baoab", que apuntan a un integrador de dinamica molecular (BAOAB) y a un potencial gaussiano anisotropo como componentes del modelo.

La innovacion central de esta Gen 3 es la convencion de gradiente: los canales Vφ y ξ son "live" en la retropropagacion (`vphi_grad_path='live'`, `xi_grad_path='live'`), de modo que el gradiente de la perdida alcanza tokens anteriores a traves de ellos. En Gen 2 ambos canales desacoplaban sus fuentes, por lo que los tokens anteriores nunca se entrenaban como contexto. El autor verifica que el pase forward es bit-identico al gemelo de Gen 2 (max |Δlogit| = 0) y que el gradiente hacia tokens anteriores pasa de exactamente 0 a no nulo. El entrenamiento usa 32.500 pasos × 32 × 512 = 532.480.000 tokens sobre OpenWebText, con un monitor de fuga causal SCAF limpio en las siete auditorias. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre el corpus OpenWebText.
- Modelado de lenguaje y evaluacion de perplejidad; no se declaran capacidades de razonamiento, codigo ni matematicas.
- Inferencia con memoria constante, sin coste cuadratico en la longitud de secuencia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se declaran modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre modelos de lenguaje no transformer: sirve como punto de comparacion controlado frente a variantes con atencion y frente a GPT-2 con presupuesto de tokens igualado, para aislar el efecto de la convencion de gradiente.
- Estudio de mecanismos de contexto: permite medir como afecta entrenar (o no) los tokens anteriores como contexto a traves de los canales Vφ y ξ, con el pase forward fijado.
- Ablaciones pre-registradas: el modelo encaja en protocolos donde la hipotesis y el umbral se congelan antes del entrenamiento (punto 67, banda 60-79), util para metodologia reproducible.
- Experimentos de eficiencia de memoria: su inferencia de memoria constante lo hace adecuado para estudiar el coste de secuencias largas sin atencion cuadratica.
- Docencia y divulgacion: ejemplo concreto de formulacion lagrangiana aplicada a modelado de lenguaje.
- Base para extensiones del ladder: el autor publica las variantes Gen 3 como ramas de una misma escalera, de modo que este modelo sirve de referencia "conservative-only" para comparar con las variantes con mecanismo de Fock (L=2 y L=4).
- Evaluacion de estabilidad de entrenamiento: con 0 watchdog, 0 picos y 0,6 % de clip-hit, es un caso de referencia para estudiar salud de entrenamiento en modelos fisicamente informados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Perplejidad de validacion en OpenWebText, bloque 512, media de las tres ultimas evaluaciones de 500 pasos:

| Modelo | PPL asentada | Frente a este modelo | Frente a GPT-2 |
|---|---:|---:|---:|
| Este modelo (Gen 3, conservative-only, live) | 57,76 | — | 1,160× |
| no-exchange, Fock on, L=4, live (Gen 3) | 50,10 | +15,3 % | 1,006× |
| no-exchange, Fock on, L=2, live (Gen 3) | 53,12 | +8,7 % | 1,066× |
| attention_potential, Fock on, L=2, live (Gen 3) | 54,21 | +6,5 % | 1,088× |
| attention_potential, live exchange (Gen 2) | 61,11 | −5,5 % | 1,227× |
| attention (Gen 2) | 63,51 | −9,1 % | 1,275× |
| no-exchange (Gen 2, Fock on) | 66,98 | −13,8 % | 1,345× |
| conservative-only (Gen 2, gemelo) | 87,93 | −34,3 % | 1,765× |
| gpt2-matched | 49,81 | +16,0 % | 1,000× |

Detalles declarados: mejor y final 57,35 en el paso 32.500; la ejecucion seguia mejorando al terminar. En el paso 3.000: 127,73 frente a 158,09 del gemelo Gen 2 (−19,2 %). El mecanismo de Fock, una vez entrenado con gradientes live, aporta un 8,0 % adicional (53,12 frente a 57,76 a la misma profundidad), pero con un coste: Vφ se vuelve inerte (cuota de −0,0002 frente a −0,291) y el refinamiento falla nueve veces peor (+1.274 % a 1,5× los pasos, frente a +143 % aquí).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con un repo de 0,6 GB, los pesos en precision completa caben holgadamente en cualquier GPU consumer, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. No se documentan A100, H100 ni RTX 4090.
- Cabe en GPU consumer: probablemente si, dado el tamano del repo (0,6 GB) y la dimension d384, pero no hay confirmacion explicita.
- Opciones de despliegue: solo se declara PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al no ser un transformer con atencion estandar, estos motores probablemente no lo soporten sin adaptacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | d384, L=2 (no disponible) | no disponible (bloque 512) | 57,76 | CC-BY-4.0 | Hugging Face |
| gpt2-matched (misma escalera) | igualado a GPT-2 | no disponible | 49,81 | no disponible | Hugging Face |
| no-exchange, Fock L=4, live | d384, L=4 | no disponible | 50,10 | no disponible | Hugging Face |
| Gemelo Gen 2 (conservative-only) | d384, L=2 | no disponible | 87,93 | no disponible | Hugging Face |

Frente a GPT-2 estandar (no incluido en la tabla porque no se aportan sus cifras en la informacion), el autor solo declara el factor 1,160× sobre la PPL de referencia. No se dispone de comparacion con modelos de proposito general de tamano similar.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion, atencion al cliente ni generacion de codigo.
- Solo ingles; sin capacidades multilingues declaradas.
- Riesgo de alucinacion: no evaluado por el autor; al ser un modelo pequeno de investigacion, se debe asumir alto.
- Sesgos conocidos: no documentados; el corpus OpenWebText arrastra los sesgos de su fuente (Reddit).
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el autor no ofrece garantias ni soporte.
- La perplejidad declarada no esta verificada de forma independiente (`verified: false`).
- El modelo seguia mejorando al final del entrenamiento; la cifra reportada es una cota, no un optimo convergido.
- No se documentan formatos de cuantizacion ni integracion con motores de inferencia estandar, lo que dificulta su despliegue fuera de PyTorch.
- Los resultados comparativos de la tabla proceden de la propia escalera del autor y comparten presupuesto de tokens; no son extrapolables a otros regimenes de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Gemelo Gen 2 (conservative-only): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- no-exchange, Fock on, L=4, live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- no-exchange, Fock on, L=2, live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- attention_potential, Fock on, L=2, live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- attention_potential, live exchange (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- attention (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- no-exchange (Gen 2, Fock on): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
