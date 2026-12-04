# 1aurent/sae_dinov2_vitb14_resid_2.cytosae

## Resumen

CytoSAE es un autoencoder disperso (sparse autoencoder, SAE) entrenado sobre el flujo residual del bloque -2 del vision transformer DinoBloom-B, un modelo fundacional especializado en imágenes de hematología. Lo desarrollan Muhammed Furkan Dasdelen, Hyesu Lim, Michele Buck, Katharina S. Götze, Carsten Marr y Steffen Schneider, en el marco del trabajo publicado en arXiv:2507.12464. Su propósito no es generar texto ni clasificar imágenes de forma directa, sino descomponer las activaciones internas del backbone en características interpretables y monitorizables, lo que lo convierte en una herramienta de interpretabilidad mecanicista aplicada a biología celular.

El modelo resuelve un problema concreto: las representaciones de los modelos de visión médica son opacas, y en un dominio como la hematología la trazabilidad de las decisiones es crítica. CytoSAE proyecta las activaciones de 768 dimensiones del backbone en un espacio disperso de 49.152 dimensiones (factor de expansión 64), de modo que cada célula queda descrita por un conjunto reducido de características activas. Se entrena sobre MLL23, un conjunto de 41.906 imágenes de sangre periférica de un solo célula que cubre 18 tipos celulares.

El checkpoint se publica como safetensors en fp32 (75,5 millones de parámetros, 0,3 GB de repositorio) junto con una implementación PyTorch independiente en `model.py`. Es relevante ahora porque forma parte de una línea creciente de SAEs aplicados a dominios científicos, y porque ofrece una vía práctica para auditar y explicar embeddings de modelos fundacionales en entornos clínicos y de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso (vanilla, ReLU) para interpretabilidad mecanicista |
| Parámetros totales | 75.547.392 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 x 224, 257 tokens por imagen) |
| Tipos de cuantización | no disponible (pesos publicados en fp32 safetensors) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32) + implementación PyTorch en `model.py` |

## Arquitectura y entrenamiento

El SAE es de tipo vanilla con activación ReLU: `sae_out = relu((x - b_dec) @ W_enc + b_enc) @ W_dec + b_dec`. Las dimensiones son d_in = 768 y d_sae = 49.152, con un factor de expansión de 64. Las filas del decodificador están normalizadas a norma unitaria y no se aplica normalización a la entrada. El punto de enganche es la salida de `blocks.10` del backbone (flujo residual, `block_layer=-2`, `module_name=resid`), con forma (batch, 257, 768). El backbone es `1aurent/vit_base_patch14_224.dinobloom` (DinoBloom-B, configuración timm `vit_base_patch14_dinov2`, entrada 224 x 224, patch de 14).

El entrenamiento se realiza sobre MLL23, con 41.906 imágenes de sangre periférica de célula única y 18 tipos celulares. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset más allá de esa cifra, ni si se emplearon técnicas de ajuste adicionales como RLHF o DPO (no aplicables en este contexto). La innovación técnica principal es la aplicación de SAEs al flujo residual de un modelo fundacional de hematología para obtener características dispersas y alineadas con morfologías celulares interpretables.

## Capacidades

- Extracción de características dispersas a partir de activaciones internas del backbone DinoBloom-B.
- Descomposición de embeddings celulares en un diccionario de 49.152 características con activación ReLU.
- Interpretabilidad mecanicista: permite identificar qué características se activan ante morfologías celulares concretas.
- Reconstrucción de activaciones (`sae_out`) con error medible frente al flujo residual original.
- Análisis por token: la salida `feature_acts` tiene forma (batch, 257, 49152), lo que permite estudiar la contribución de cada parche de la imagen.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües: opera exclusivamente sobre imágenes.
- No incorpora modo thinking, visión general ni audio; su dominio es la hematología.

## Casos de uso

- Auditoría de modelos clínicos: en un pipeline de clasificación de células sanguíneas, CytoSAE permite inspeccionar qué características del backbone se activan en cada caso y detectar atajos o correlaciones espurias antes de desplegar el sistema.
- Investigación en interpretabilidad: sirve como objeto de estudio para comparar SAEs entrenados sobre distintos backbones o capas, midiendo dispersión, reconstrucción y alineación con conceptos biológicos.
- Descubrimiento de subpoblaciones celulares: las activaciones dispersas pueden agruparse para identificar morfologías o estados celulares poco representados en MLL23, guiando análisis posteriores.
- Control de calidad de datos: al analizar imágenes de laboratorio, las características activas ayudan a detectar artefactos de tinción, desenfoque o preparaciones atípicas antes de que contaminen el entrenamiento.
- Docencia y formación: permite visualizar de forma tangible qué "ve" un modelo fundacional en una imagen de sangre periférica, con fines explicativos en hematología.
- Desarrollo de modelos más interpretables por diseño: los diccionarios aprendidos pueden usarse como supervisión auxiliar o como capa de post-procesado en nuevos clasificadores celulares.
- Validación regulatoria: en entornos con requisitos de explicabilidad, el SAE aporta evidencia cuantitativa sobre las representaciones internas del modelo, complementando métricas de rendimiento agregadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el SAE en fp32 ocupa aproximadamente 0,3 GB; sumado al backbone DinoBloom-B (ViT-B, ~86 M de parámetros), la inferencia completa cabe holgadamente en 2-4 GB de VRAM según el tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 en adelante).
- Opciones de despliegue: PyTorch nativo con `model.py` del repositorio; el backbone se carga vía `timm` con `hf-hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un ViT-B con 257 tokens y un SAE de 49.152 dimensiones, la inferencia por imagen es del orden de milisegundos en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CytoSAE (este) | SAE sobre DinoBloom-B | 75,5 M | 224 x 224, 257 tokens | MIT | Hugging Face |
| DinoBloom-B | ViT fundacional hematología | ~86 M | 224 x 224 | no disponible en la información | Hugging Face (`1aurent/vit_base_patch14_224.dinobloom`) |
| SAEs genéricos sobre ViT (p. ej. en literatura de interpretabilidad) | SAE sobre activaciones de ViT | variable | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre CytoSAE y otras alternativas en la información proporcionada; la comparación se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- El SAE está entrenado exclusivamente sobre MLL23 y el dominio de hematología; su comportamiento fuera de ese dominio (otras modalidades de imagen médica o imágenes naturales) no está caracterizado.
- No es un modelo generativo ni un clasificador: no produce predicciones directas de tipo celular, sino representaciones dispersas que deben interpretarse con análisis adicionales.
- Riesgo de interpretaciones erróneas: las características dispersas no equivalen necesariamente a conceptos biológicos; requieren validación experimental.
- La calidad de las características depende del backbone y de la capa elegida (`blocks.10`); cambios en el backbone invalidan el SAE.
- Sesgos potenciales heredados de MLL23: desbalance entre los 18 tipos celulares, posible sobrerrepresentación de morfologías frecuentes y sesgo de centro o de protocolo de tinción.
- Licencia MIT permite uso comercial, pero el uso clínico real exige validación regulatoria independiente y no está cubierto por la licencia.
- No se documentan limitaciones idiomáticas porque el modelo no procesa texto.
- El repositorio tiene un número muy bajo de descargas (31) y ningún like en el momento de la consulta, lo que sugiere escasa validación comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1aurent/sae_dinov2_vitb14_resid_2.cytosae
- Backbone DinoBloom-B: https://huggingface.co/1aurent/vit_base_patch14_224.dinobloom
- Repositorio GitHub: https://github.com/dynamical-inference/cytosae
- Checkpoint original: https://nefeli.helmholtz-munich.de/records/fdn7v-4vt65
- Paper CytoSAE: https://arxiv.org/abs/2507.12464
- Paper DinoBloom: https://arxiv.org/abs/2404.05022
- Licencia: https://github.com/dynamical-inference/cytosae/blob/main/LICENSE
