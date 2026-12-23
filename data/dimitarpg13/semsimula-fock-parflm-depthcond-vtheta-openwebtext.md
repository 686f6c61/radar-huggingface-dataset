# dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext

## Resumen

`semsimula-fock-parflm-depthcond-vtheta-openwebtext` es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13` dentro de la familia SemSimula / PARFLM (Physics-Aware Riemannian Field Language Model). No es un transformer: prescinde por completo del bloque de atención y modela la generación de texto como un sistema conservativo con un potencial escalar `V_theta`, inspirado en mecánica lagrangiana, espacio de Fock y geometría riemanniana. En esta variante concreta, `V_theta` se implementa como un banco de pozos gaussianos condicionados por profundidad y multi-contexto, con canales virtuales de registro (`virtual-registers`) y enrutamiento disperso.

El checkpoint está entrenado sobre OpenWebText (inglés) con dimensión `d=384` y `L=16` capas, y declara una perplejidad de validación de 27,23. Es relevante ahora no por su rendimiento —que el propio autor ha puesto en duda— sino como caso de estudio metodológico: la model card documenta una **fuga causal arquitectónica** en el mecanismo de canal inverso de Fock, que comparte un estado de registro global entre todas las posiciones de un mismo paso de integración y permite que información de tokens futuros contamine predicciones pasadas. El autor ha marcado el modelo como **superseded** (sustituido por una línea anisotrópica con regularización de acoplamiento de Fock) y mantiene el repositorio solo por continuidad de enlaces.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM v2.1: modelo de lenguaje conservativo sin bloques de atención, con potencial escalar `V_theta` gaussiano condicionado por profundidad y multi-contexto, canales virtuales de registro y enrutamiento disperso |
| Parámetros totales | no disponible (repo de 2,6 GB; dimensión `d=384`, `L=16` capas) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (librería declarada: `pytorch`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la línea PARFLM (Physics-Aware Riemannian Field Language Model) de SemSimula, una familia de "conservative language models" que reformula la predicción del siguiente token como la evolución de un sistema físico con potencial escalar conservativo, en lugar de la suma ponderada de atenciones habitual. Los tags de la model card enumeran los componentes: espacio de Fock, canales `xi` múltiples, potencial `V_theta` estructurado como mezcla gaussiana, registros virtuales, canal inverso con conservatividad controlada, enrutamiento disperso, embeddings no atados y geometría riemanniana con geodésicas. La variante aquí publicada es la versión isotrópica del potencial gaussiano a `d=384` y `L=16`.

El entrenamiento se realizó sobre el split de entrenamiento de `Skylion007/openwebtext` (inglés) con un schedule WSD (warmup-stable-decay). No se dispone de datos sobre el número total de tokens procesados, la composición exacta del dataset ni si se aplicó RLHF, DPO o ajuste por instrucciones. La innovación técnica declarada es el reemplazo del MLP de `V_theta` por un banco de pozos gaussianos condicionados por profundidad y multi-contexto; sin embargo, el mecanismo de canal inverso introduce la fuga causal descrita en la sección de limitaciones.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje a escala OpenWebText con perplejidad declarada de 27,23 en validación (sujeta a revisión por fuga causal).
- Potencial escalar estructurado con mezcla gaussiana y condicionamiento por profundidad, orientado a investigación en modelos conservativos.
- Enrutamiento disperso y canales virtuales de registro como mecanismos de memoria interna.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión, audio ni modo de razonamiento explícito.
- Multilingüismo: no soportado; solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como referencia reproducible para estudiar modelos de lenguaje basados en potenciales conservativos y geometría riemanniana, comparando su comportamiento con líneas de atención estándar.
- Análisis de fuga causal en modelos no transformers: el repositorio y su auditoría asociada documentan un caso concreto de cómo un estado de registro compartido entre posiciones rompe la causalidad, útil para diseñar pruebas de sensibilidad a perturbaciones futuras en arquitecturas experimentales.
- Estudio de mecanismos de memoria por registros virtuales: los canales de registro y el enrutamiento disperso permiten experimentar con formas de memoria global sin atención, evaluando su coste en fidelidad autoregresiva.
- Reproducción de experimentos de ablación: la comparación declarada entre 27,23 y 125,94 de perplejidad (con y sin canal inverso) permite validar pipelines de entrenamiento y evaluación en entornos de investigación.
- Docencia y formación en modelado físico del lenguaje: el modelo ilustra cómo trasladar formalismos de mecánica lagrangiana y espacio de Fock a un sistema de generación de texto, con artefactos y notas técnicas publicadas.
- Punto de partida para la línea sucesora anisotrópica: dado que el autor recomienda migrar a los checkpoints `anisogaussian-vtheta`, este modelo sirve como baseline histórico para comparar la evolución de la familia SemSimula.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Métrica | Valor | Verificado |
|---|---|---|---|---|---|
| text-generation | OpenWebText (`Skylion007/openwebtext`) | validation | Perplexity | 27,23 | No |

Advertencia del propio autor: la perplejidad de 27,23 **no debe citarse como resultado validado**. Una auditoría causal posterior identificó una fuga de información futura en el canal inverso de Fock. En un checkpoint posterior de la misma arquitectura (paso 103.500, PPL declarada 9,50) se midió:

| Métrica | Valor |
|---|---|
| PPL estándar (con fuga, la reportada) | 7,69 |
| PPL honesta (sin fuga, objetivo reubicado) | 258,07 |
| Inflación de NLL | +3,51 nats |
| Factor de inflación de PPL | ~33× |

La PPL honesta de este checkpoint concreto (27,23) no se ha medido, pero la fuga está presente por construcción (`reverse_channel_scale` > 0 y estado de registro no prefix-causal).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 2,6 GB, lo que sugiere que los pesos en precisión nativa caben holgadamente en una GPU consumer de 8-12 GB; no obstante, el autor no publica cifras de VRAM ni de precisión de los pesos.
- GPU recomendadas: no disponibles. Por tamaño de repositorio, una RTX 3060/4060 de 12 GB o superior debería ser suficiente para cargar los pesos, pero no hay confirmación del autor.
- Cabe en GPU consumer: probablemente sí, según el tamaño del repo; sin datos oficiales.
- Opciones de despliegue: el modelo declara `library_name: pytorch`, por lo que la ruta esperada es cargar los pesos con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables directos publicados en la información disponible: la arquitectura PARFLM no es un transformer y no existen alternativas equivalentes en el ecosistema con las que contrastar parámetros, contexto o licencia. Como referencia de la propia familia SemSimula, el autor señala que la línea anisotrópica (`anisogaussian-vtheta`) supera de forma consistente a esta variante isotrópica en todas las escalas probadas:

| Modelo | Variante de `V_theta` | Escala | Estado |
|---|---|---|---|
| Este modelo (`depthcond-vtheta-openwebtext`) | Gaussiana isotrópica, condicionada por profundidad | d=384, L=16 | Superseded, bajo revisión de fuga causal |
| `anisogaussian-vtheta-owt-d384-gammasweep` | Gaussiana anisotrópica con regularización de acoplamiento de Fock | d=384, L=16 | Diagnóstico publicado |
| `anisogaussian-vtheta-owt-d768-gammasweep` | Gaussiana anisotrópica | d=768, L=16 | Diagnóstico publicado |
| `anisogaussian-vtheta-owt-d1024-gammasweep` | Gaussiana anisotrópica | d=1024, L=16 | Diagnóstico publicado |

No se dispone de comparativas con transformers estándar de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- **Fuga causal arquitectónica confirmada**: el canal inverso de Fock comparte un estado de registro global entre todas las posiciones de un paso de integración, de modo que tokens futuros influyen en predicciones pasadas. La perplejidad declarada de 27,23 está inflada y no es válida como métrica autoregresiva.
- **Modelo superseded y sin mantenimiento**: el autor lo declara deprecado y lo conserva solo por continuidad de enlaces; recomienda usar la línea anisotrópica.
- **Idioma**: solo inglés; no hay soporte multilingüe.
- **Licencia CC-BY-4.0**: permite uso comercial con atribución, pero al tratarse de un checkpoint de investigación con métricas no validadas, su uso en producción no está justificado técnicamente.
- **Riesgo de alucinación**: no evaluado; no hay datos de benchmarks de razonamiento, código o matemáticas.
- **Longitud de contexto**: no disponible, lo que impide planificar despliegues con ventanas largas.
- **Formato y despliegue**: sin pesos GGUF ni integración documentada con servidores de inferencia estándar (vLLM, TGI, Ollama).
- **Sesgos**: no documentados; el entrenamiento sobre OpenWebText hereda los sesgos habituales de texto web en inglés.
- **Trazabilidad**: la métrica de perplejidad está marcada como `verified: false` en el `model-index`.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext
- Colección de la familia SemSimula SPLM: https://huggingface.co/collections/dimitarpg13/semantic-simulation-splm-model-family
- Línea sucesora anisotrópica (ancla TinyStories): https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Sucesor d=384 gamma-sweep: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep
- Sucesor d=768 gamma-sweep: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep
- Sucesor d=1024 gamma-sweep: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep
- Línea base Fock-PARFLM: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Auditoría de fuga causal: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Fock-PARFLM_Causal_Leak_Audit_Results.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
