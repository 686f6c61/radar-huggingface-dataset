# matrixyao20260809/matrixyao-1.5b-lora

## Resumen

MatrixYao 1.5B es un ajuste fino mediante LoRA del modelo Qwen2.5-1.5B-Instruct de Alibaba, desarrollado por el usuario matrixyao20260809 y publicado con licencia Apache 2.0. Su propósito es muy específico: servir como motor de inferencia local y completamente offline dentro de la aplicación Android MatrixYao (方寸衍), una app gratuita, sin anuncios ni cuentas que ofrece herramientas de la cultura tradicional china como la adivinación con el I Ching, el almanaque lunar (Tong Shu) y las cartas de estrellas voladoras (紫白飛星). El modelo se distribuye en formato GGUF con cuantización Q4_K_M de aproximadamente 986 MB, pensado para ejecutarse en dispositivos móviles mediante llama.cpp o llama.rn.

Arquitectura y tamaño: se trata de un transformer denso de la familia Qwen2, con 1.543.714.304 parámetros totales según los safetensors del repositorio. El ajuste LoRA se ha fusionado con el modelo base y posteriormente se ha cuantizado a 4 bits para reducir el espacio en disco y los requisitos de memoria, de modo que quepa y funcione en un teléfono Android de gama media.

La relevancia de este modelo es acotada pero clara: ejemplifica el patrón de modelos pequeños, cuantizados y especializados que se despliegan en el borde (on-device) para preservar la privacidad del usuario, ya que todas las consultas, historiales y notas permanecen en el dispositivo sin subir a la nube. No está pensado como un modelo de propósito general ni compite en benchmarks de razonamiento o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (fine-tuning LoRA fusionado y cuantizado) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits, ~986 MB) |
| Idiomas soportados | Chino tradicional (zh-Hant) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 1.0 GB); safetensors disponibles en el modelo base |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Runtime objetivo | llama.cpp / llama.rn en Android |
| Tamano del repositorio | 1.0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso con atención causal estándar de la familia Qwen2. Sobre esa base se aplicó un ajuste fino con LoRA (Low-Rank Adaptation), cuyos adaptadores se fusionaron posteriormente con los pesos originales y se cuantizaron a GGUF Q4_K_M para su distribución. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación adicionales como RLHF o DPO más allá de las ya presentes en el modelo base.

La innovación técnica principal no reside en la arquitectura, sino en el pipeline de despliegue: un modelo de 1.5B parámetros comprimido a menos de 1 GB que se ejecuta íntegramente en el dispositivo mediante llama.cpp, sin conexión a red. Esto permite integrar inferencia generativa en una app Android con requisitos de almacenamiento y memoria moderados, y con la garantía de que ningún dato del usuario abandona el teléfono.

## Capacidades

- Generación de texto conversacional en chino tradicional e inglés, orientada a la interpretación contextual de tiradas del I Ching y consultas del almanaque.
- Interpretación de hexagramas del I Ching (hexagrama original y transformado) y de elementos del almanaque lunar (deidades regentes, actividades auspiciosas, direcciones de conflicto).
- Soporte de conversación multi-turno dentro de la app, con historial gestionado localmente.
- Inferencia 100% offline en dispositivos Android mediante llama.cpp / llama.rn.
- Capacidades multilingües limitadas a chino tradicional e inglés según la model card.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Interpretación de tiradas del I Ching en la app MatrixYao: el modelo recibe el hexagrama obtenido y genera una lectura contextual personalizada, aprovechando su ajuste específico sobre textos culturales chinos y funcionando sin conexión.
- Consulta del almanaque diario: el usuario pregunta por actividades auspiciosas o direcciones de conflicto del día y el modelo responde combinando los datos del almanaque con explicaciones en lenguaje natural.
- Diario de reflexión personal: el modelo puede mantener conversaciones de acompañamiento reflexivo sobre las notas del usuario, con la garantía de que todo el contenido permanece en el dispositivo.
- Aplicaciones Android de nicho cultural: sirve como plantilla para desarrolladores que quieran integrar un LLM pequeño y cuantizado en apps de patrimonio cultural, religión comparada o divinización tradicional sin depender de APIs en la nube.
- Despliegue en entornos con conectividad limitada o requisitos estrictos de privacidad: al no requerir red, es adecuado para dispositivos sin datos móviles o para usuarios que no quieren que sus consultas salgan del teléfono.
- Prototipado de asistentes on-device: con menos de 1 GB de pesos, es un candidato para experimentar con inferencia local en Android mediante llama.rn antes de escalar a modelos mayores.
- Educación sobre cultura tradicional china: puede explicar conceptos del I Ching, el Tong Shu y las estrellas voladoras a usuarios angloparlantes o sinohablantes en un contexto conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en torno a 1-1,5 GB de memoria para el archivo GGUF Q4_K_M de ~986 MB, más overhead del runtime y del contexto.
- GPU recomendadas: no aplica en el escenario objetivo; el modelo está diseñado para CPU móvil (ARM) mediante llama.cpp. En escritorio podría ejecutarse en cualquier GPU consumer, aunque no es su propósito.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1050 Ti o superior), aunque el objetivo declarado es Android.
- Opciones de despliegue: llama.cpp y llama.rn (runtime oficial de la app); otras herramientas compatibles con GGUF como Ollama o LM Studio podrían cargarlo, aunque no están declaradas por el autor.
- Latencia y throughput: no disponibles. Dependerán del SoC del dispositivo Android y de la longitud de contexto utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| MatrixYao 1.5B (este) | 1,54B | No disponible | Apache 2.0 | Cultura tradicional china, on-device Android | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (modelo base) | Apache 2.0 | Asistente general | Safetensors, GGUF, múltiples runtimes |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Gemma Terms of Use | Asistente general | Safetensors, GGUF |
| Phi-3.5-mini Instruct | 3,8B | 128.000 tokens | MIT | Razonamiento y código | Safetensors, GGUF |

La comparativa es orientativa: MatrixYao es un ajuste de nicho sobre Qwen2.5-1.5B y no se han publicado métricas que permitan comparar su rendimiento con las alternativas. Su ventaja diferencial es el tamaño reducido (menos de 1 GB cuantizado) y la especialización cultural, no el rendimiento generalista.

## Limitaciones y advertencias

- El modelo está ajustado para un dominio muy concreto (I Ching, almanaque, estrellas voladoras); su rendimiento fuera de ese ámbito será inferior al del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinación en interpretaciones culturales: puede generar lecturas plausibles pero inventadas de hexagramas o del almanaque; la app lo presenta como referencia cultural, no como asesoramiento.
- Idiomas limitados a chino tradicional e inglés según la model card; no se declara soporte de castellano ni de otros idiomas.
- La model card incluye un descargo explícito: el modelo no proporciona consejo médico, psicológico, legal, financiero ni de inversión.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo base; no se han publicado evaluaciones de la degradación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye asociado a una app concreta.
- No se declaran capacidades de tool calling, agentes ni visión, lo que limita su uso en pipelines automatizados complejos.
- La longitud de contexto efectiva no está documentada; conviene asumir la del modelo base (32.768 tokens) con cautela y verificar en el runtime.

## Enlaces

- Hugging Face: https://huggingface.co/matrixyao20260809/matrixyao-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Google Play (Android): https://play.google.com/store/apps/details?id=com.matrixyao.app
- Sitio oficial (inglés): https://matrixyao2026.github.io/matrixyao/en/
- Sitio oficial (chino tradicional): https://matrixyao2026.github.io/matrixyao/
- Política de privacidad: https://matrixyao2026.github.io/matrixyao/privacy.html
