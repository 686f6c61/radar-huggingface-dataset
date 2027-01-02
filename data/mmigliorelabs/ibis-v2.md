# MMiglioreLabs/IBIS-V2

## Resumen

IBIS V2 es una arquitectura neuronal presentada por MMiglioreLabs como un sistema fundacional omnimodal, híbrido y orientado a ejecución local y sin dependencia de la nube. El autor la describe como un proyecto de investigación privada en curso, por lo que los pesos del modelo, el recuento de parámetros y las fechas de publicación se omiten de forma intencionada mientras continúan el entrenamiento y la validación.

La propuesta técnica combina un backbone híbrido de Mamba-3 (modelo de espacio de estados) intercalado con atención de consultas agrupadas (GQA), capacidad dispersa mediante MoE y memoria de n-gramas, y cuantización ternaria nativa (BitLinear con cuantización consciente del entrenamiento). A ello se añaden módulos multimodales de visión, OCR, audio y vídeo, así como trazas de razonamiento y soporte de llamadas a herramientas.

Resulta relevante porque plantea un diseño de "IA soberana" ejecutable en Apple Silicon y GPU de estación de trabajo, con un repo de Hugging Face de 0,0 GB y sin descargas ni "likes" en el momento de la consulta. Al no existir pesos publicados, la ficha se limita a documentar lo que el autor declara en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-3 SSM intercalado con Grouped-Query Attention (GQA), más Sparse MoE y memoria de n-gramas ("Engram") |
| Parametros totales | no disponible (omisión intencionada por el autor) |
| Parametros activos | no disponible (arquitectura MoE dispersa, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BitLinear ternario con QAT (Straight-Through Estimator); kernels GGUF TQ2 y Apple Metal |
| Idiomas soportados | Italiano, inglés y multilingüe (según etiquetas de la model card) |
| Licencia | `mmigliorelabs-research-proprietary` (licencia "other") |
| Formato de pesos | no disponible (el repo de Hugging Face no contiene pesos: 0,0 GB) |

## Arquitectura y entrenamiento

El backbone es híbrido: bloques de Mamba-3 (SSM con kernels Triton propios) se intercalan con capas de atención GQA, con el objetivo declarado de combinar coste lineal en contextos largos con recuperación asociativa exacta. Sobre ese backbone se añade capacidad dispersa mediante MoE, una "Predictive Prefetch Head" y una memoria de n-gramas denominada Engram, orientadas a reducir la latencia de streaming en ejecución local.

La cuantización ternaria se integra durante el entrenamiento (QAT con estimador de gradiente recto) y se acompaña de kernels GGUF TQ2 y Metal para inferencia compacta en hardware de consumo. Para razonamiento y agencia el autor declara trazas nativas con etiquetas think, refinamiento recursivo multi-loop y soporte de `tool_call`. Las rutas multimodales incluyen un Vision Encoder V2 con mosaicos dinámicos, un tokenizador visual VQ, una cabeza de imagen por flujo rectificado, un códec de audio nativo, un Video-VAE causal 3D, un DiT conjunto de flow-matching audio-vídeo y una cabeza de sincronización labial.

No se han publicado datos sobre volumen de tokens de entrenamiento, composición del dataset, fases de RLHF/DPO ni cifras de validación: el autor indica que el entrenamiento sigue en curso. El único detalle de evolución mencionado es un esquema de "safe-checkpoint" con espacios de nombres de parámetros aislados y puertas residuales inicializadas a cero.

## Capacidades

- Generación de texto multilingüe con especial atención a italiano e inglés.
- Razonamiento paso a paso con trazas nativas (etiquetas think) y auto‑corrección mediante refinamiento recursivo multi-loop.
- Llamada a herramientas (`tool_call`) con ejecución declarada como determinista.
- Agenticidad y razonamiento multi-paso según el diseño del autor.
- Visión y OCR sobre documentos mediante mosaicos dinámicos y tokenizador visual VQ.
- Comprensión y generación de imágenes (cabeza de imagen con flujo rectificado).
- Audio nativo (códec de audio V2), comprensión de vídeo temporal (Video-VAE 3D causal) y generación audio‑vídeo sincronizada con cabeza de lip‑sync.
- Ejecución local y offline, sin dependencias de nube.

## Casos de uso

- Atención al cliente multilingüe en italiano e inglés: el diseño híbrido SSM+GQA busca mantener coste lineal en conversaciones largas, aunque la ventana de contexto exacta no está publicada.
- OCR y extracción de documentos: el Vision Encoder V2 con mosaicos dinámicos y tokenizador VQ apunta a digitalización de facturas, formularios y archivos escaneados en local.
- Asistente de escritorio soberano: la combinación de cuantización ternaria y kernels Metal/GGUF TQ2 apunta a inferencia en Apple Silicon sin enviar datos a servidores externos.
- Automatización de flujos con herramientas: el soporte de `tool_call` y el refinamiento multi-loop permiten encadenar llamadas a APIs y funciones en pipelines deterministas.
- Accesibilidad y transcripción audiovisual: el códec de audio nativo y el Video-VAE causal 3D encajan en subtitulado y análisis de vídeo sin salida a la nube.
- Generación de vídeo con audio sincronizado: el DiT de flow-matching audio‑vídeo y la cabeza de lip‑sync se orientan a contenido donde el habla debe cuadrar con el movimiento labial.
- Despliegue en entornos aislados (defensa, salud, industria): la premisa "zero cloud dependency" y la licencia propietaria de investigación encajan en escenarios con requisitos de confidencialidad, siempre que se aclaren los términos de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay recuento de parámetros ni pesos publicados).
- GPU recomendadas: no disponible. El autor menciona Apple Silicon con Metal y "workstation GPUs" en términos genéricos.
- Cabe en GPU de consumo: presumiblemente sí según el diseño (cuantización ternaria y kernels GGUF TQ2/Metal), pero sin cifras que lo confirmen.
- Opciones de despliegue: no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI; la model card solo cita kernels GGUF TQ2 y Apple Metal.
- Latencia y throughput: no disponibles. El autor afirma velocidad lineal en contextos largos, pero no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IBIS V2 (MMiglioreLabs) | Híbrida Mamba-3 + GQA + MoE, multimodal | no disponible | no disponible | `mmigliorelabs-research-proprietary` | Solo model card; sin pesos (repo 0,0 GB) |
| Alternativas de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Los pesos del modelo no están publicados: el repositorio ocupa 0,0 GB y no permite su descarga ni evaluación.
- No hay cifras de parámetros, contexto, datos de entrenamiento ni benchmarks; toda la información proviene de la model card del autor.
- Licencia `mmigliorelabs-research-proprietary`: uso comercial restringido o no autorizado por defecto; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación no caracterizado: el autor declara trazas de razonamiento verificadas, pero no hay evidencia pública ni evaluaciones independientes.
- Cobertura lingüística declarada como italiano, inglés y multilingüe, sin evaluación por idioma; el castellano no figura explícitamente.
- Las capacidades multimodales (visión, audio, vídeo, generación de imagen, lip-sync) son afirmaciones de diseño, no funcionalidades comprobadas.
- Modelo en investigación privada con entrenamiento en curso: cambios de arquitectura, checkpoint o licencia son plausibles sin aviso.
- Ausencia de documentación de despliegue (vLLM, llama.cpp, Ollama) más allá de la mención de kernels GGUF TQ2 y Metal.

## Enlaces

- Hugging Face: https://huggingface.co/MMiglioreLabs/IBIS-V2
- Web oficial: https://mmiglioreibis.com
- Paper técnico en Zenodo: https://zenodo.org/records/25887214
- GitHub: https://github.com/mmigliorelabs-ibis
