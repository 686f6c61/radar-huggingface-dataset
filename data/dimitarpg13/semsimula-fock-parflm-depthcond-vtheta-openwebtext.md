# dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext

## Resumen
`semsimula-fock-parflm-depthcond-vtheta-openwebtext` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia Semantic Simulation SPLM. No es un transformer: emplea una arquitectura PARFLM (Physics-Informed Conservative Language Model) inspirada en mecánica lagrangiana, con un potencial escalar V_theta condicionado por profundidad y un mecanismo de espacio de Fock que actúa como canal inverso. El checkpoint fue entrenado sobre OpenWebText (inglés) con un tamaño de repositorio de 2,6 GB.

El modelo resuelve, a nivel de investigación, la pregunta de si un modelo de lenguaje sin bloques de atención ni mecanismos transformer, basado en dinámicas conservativas y geometría riemanniana, puede modelar texto autoregresivo. Su relevancia es experimental y académica: explora alternativas al attention y aporta datos sobre estabilidad, conservatividad y geometría de representaciones, no sobre rendimiento de producción.

Sin embargo, la model card declara que el checkpoint está **superseded** (reemplazado por la línea anisotrópica de Gaussian V_theta) y que existe un **causal leak arquitectónico** en el canal inverso de Fock: el estado de registro global no es prefijo-causal, por lo que la perplejidad declarada de 27,23 no debe citarse como resultado válido. El propio autor recomienda no usar este modelo para trabajo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARFLM v2.1, no transformer: sin bloques de atención, con espacio de Fock, potencial escalar V_theta condicionado por profundidad (mezcla gaussiana), registros virtuales, enrutamiento disperso y geometría riemanniana |
| Parametros totales | no disponible (dimensión de modelo d=384 y L=16 declarados; recuento exacto de parámetros no publicado) |
| Parametros activos | no disponible (no es MoE declarado; incluido aquí solo como referencia) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño de repo 2,6 GB). No se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento
PARFLM (Physics-Informed Conservative Language Model) v2.1 es una arquitectura de lenguaje **no transformer y sin bloques de atención**. En lugar de self-attention, modela la generación como un sistema dinámico con un potencial escalar V_theta condicionado por la profundidad de capa, con estructura de mezcla gaussiana (isotrópica en este checkpoint). El modelo incorpora un espacio de Fock con canales múltiples (multi-channel-xi) y un canal inverso que mezcla el contenido de cada token en un estado de registro global compartido. Además, emplea embeddings no atados (untied), combinación de registros virtuales, "controlled conservativity", enrutamiento disperso y un esquema de schedule WSD (warmup-stable-decay). La geometría riemanniana y las geodésicas se usan para analizar la dinámica del modelo.

El entrenamiento se hizo sobre el dataset **Skylion007/openwebtext** en inglés. El número de tokens, la composición exacta y si hubo RLHF/DPO no están disponibles en la información proporcionada. La model card documenta que el checkpoint pertenece a la fase 2 (d=384, L=16, cadena isotrópica) y que fue superado por la línea anisotrópica de Gaussian V_theta con regularización de acoplamiento de Fock; los runs completos de esa línea en escala OpenWebText no terminaron (inestabilidad Verlet a los pasos 17.100 y 11.254). El programa continuó con el integrador CfC + BAOAB en las colecciones Gen 2 y Gen 3.

## Capacidades
- Generación de texto autoregresivo en inglés (pipeline declarado: text-generation).
- Modelado de lenguaje de investigación con arquitectura física y no transformer; útil para estudiar dinámicas conservativas y geometría riemanniana.
- Razonamiento, código, matemáticas: no disponible en la información proporcionada (no se documentan evaluaciones).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible; el modelo declara únicamente inglés.
- Capacidad especial: arquitectura con espacio de Fock, canales múltiples, registros virtuales y potencial escalar condicionado por profundidad. Nota importante: el canal inverso de Fock presenta un **causal leak** arquitectónico documentado por el propio autor.

## Casos de uso
- Investigación arquitectónica sobre alternativas al attention: el modelo sirve como referencia experimental para estudiar si dinámicas lagrangianas y conservativas pueden modelar lenguaje, comparando su dinámica frente a transformers de tamaño similar en métricas de estabilidad y geometría.
- Auditoría de causalidad en modelos generativos: el causal leak documentado ofrece un caso de estudio sobre cómo detectar filtración de información futura en arquitecturas con estado global compartido, y cómo diseñar sondas de perturbación futura.
- Estudio de geometría riemanniana de representaciones: el uso de geodésicas y geometría riemanniana permite analizar trayectorias de estados internos y comparar la estructura latente frente a modelos transformer.
- Reproducción experimental y benchmarking de investigación: la perplejidad de 27,23 sobre la validación de OpenWebText (con la salvedad del causal leak) puede usarse como punto de partida para reproducir la línea isotrópica y contrastarla con la anisotrópica.
- Análisis de políticas de regularización en modelos de energía: el control de conservatividad, el enrutamiento disperso y la regularización de acoplamiento de Fock son candidatos a estudiar en el diseño de modelos basados en energía.
- Educación y divulgación técnica: como ejemplo didáctico de cómo implementar un modelo de lenguaje sin atención con espacio de Fock, utilidad en cursos de ML avanzado sobre alternativas a transformers.

Ninguno de estos casos corresponde a producción: el modelo está marcado como superseded y con perplejidad no válida.

## Benchmarks y rendimiento

Los datos declarados por el autor (model-index) son los siguientes. Todos las métricas tienen `verified: false`.

| Dataset | Split | Metrica | Valor | Nota |
|---|---|---|---|---|
| Skylion007/openwebtext | validation | Validation Perplexity | 27,23 | Declarado por el autor; en revisión por causal leak |
| — (comparativa interna) | — | PPL con reverse-channel vs sin reverse-channel | 27,23 vs 125,94 | Ablation relativa del autor; ambas infladas por el mismo leak |

Advertencia del autor: el probe causal en un checkpoint posterior de fase 3 (paso 103.500, PPL declarada 9,50) mostró PPL estándar (con leak) 7,69 frente a PPL honesta (sin leak) 258,07, con inflación de NLL de +3,51 nats y factor de inflación de PPL de ~33×. El PPL honesto de este checkpoint concreto no está medido, pero el leak está presente por construcción. Por tanto, **27,23 no debe citarse como resultado validado**.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 2,6 GB en PyTorch, lo que da una cota inferior del peso de los parámetros (en precisión nativa), pero el recuento de parámetros no está publicado.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; la ausencia de datos de parámetros y de cuantizaciones impide estimarlo con rigor.
- Opciones de despliegue: el modelo declara `library_name: pytorch` y pipeline text-generation; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura personalizada sin soporte en esos ecosistemas, lo plausible es carga directa con PyTorch y código propio del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información proporcionada. Se puede señalar la relación con la línea sucesora del mismo autor, que constituye la comparación natural:

| Modelo | Estado | Arquitectura | Licencia |
|---|---|---|---|
| semsimula-fock-parflm-depthcond-vtheta-openwebtext | Superseded (fase 2, isotrópica) | PARFLM v2.1, sin attention, espacio de Fock | cc-by-4.0 |
| semsimula-fock-parflm-anisogaussian-vtheta | Línea sucesora activa | Gaussiana anisotrópica, pozos de precisión de bajo rango, regularizador de acoplamiento log-barrier | no disponible |
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep | Línea sucesora en escala OWT (solo sweep diagnóstico) | Ídem anterior, d=384 | no disponible |

No se dispone de comparación numérica con transformers de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias
- **Causal leak arquitectónico**: el canal inverso de Fock comparte un estado de registro global entre posiciones dentro del mismo paso de integración. Tokens posteriores filtran información hacia tokens anteriores, violando la causalidad estricta requerida para perplejidad autoregresiva válida. El propio autor lo documenta y declara que la PPL de 27,23 está bajo revisión y no debe citarse como validada.
- **Checkpoint superseded**: el modelo está marcado como deprecated y no mantenido; la línea anisotrópica lo ha superado en todas las escalas probadas. El repositorio se conserva solo por continuidad de enlaces.
- **Rendimiento real desconocido**: la perplejidad honesta de este checkpoint concreto no se ha medido; lo esperable, por analogía con el probe de fase 3 (~33× de inflación), es una calidad muy inferior a la reportada.
- **Idioma**: solo inglés; no hay soporte multilingüe declarado.
- **Contexto**: longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- **Licencia**: CC BY 4.0 permite uso comercial y obras derivadas con atribución, pero el estado experimental y el defecto causal desaconsejan cualquier uso en producción.
- **Despliegue**: arquitectura no estándar sin soporte declarado en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que complica la puesta en marcha.
- **Ausencia de verificaciones independientes**: todas las métricas están marcadas como `verified: false`.
- **Reproducibilidad de la línea sucesora**: los runs completos anisotrópicos en OpenWebText se detuvieron por inestabilidad del integrador Verlet (pasos 17.100 y 11.254), lo que indica problemas de estabilidad numérica en la familia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext
- Colección Semantic Simulation SPLM: https://huggingface.co/collections/dimitarpg13/semantic-simulation-splm-model-family
- TinyStories anchor de la línea anisotrópica: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Sucesor OWT d=384 gamma-sweep: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep
- Sucesor OWT d=768 gamma-sweep: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep
- Sucesor OWT d=1024 gamma-sweep: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep
- Tarjeta del fallo de estabilidad Verlet (d=384): https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-verlet-instability
- Auditoría del causal leak de Fock-PARFLM: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Fock-PARFLM_Causal_Leak_Audit_Results.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
