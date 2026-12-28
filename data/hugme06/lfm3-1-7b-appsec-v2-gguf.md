# Hugme06/LFM3-1.7B-AppSec-v2-GGUF

## Resumen

LFM3-1.7B-AppSec-v2-GGUF es un ajuste fino experimental del modelo base LiquidAI/LFM3-1.7B-Base, publicado por el usuario Hugme06 en formato GGUF y orientado a auditoria de codigo y deteccion de vulnerabilidades (AppSec). El modelo tiene 1,73 mil millones de parametros y esta pensado para inferencia local y privada en Mac y iPhone mediante llama.cpp, con soporte para Apple Silicon.

La relevancia practica del modelo reside en su salida estructurada en JSON con campos como `vulnerable`, `cwe_id`, `severity`, `root_cause` y `remediation`, lo que facilita integrarlo en pipelines de analisis estatico. La ficha del autor documenta tambien resistencia a inyeccion de prompts incrustados en comentarios de codigo y un pipeline de entrenamiento en tres fases (CPT, SFT y DPO), aunque la advertencia mas importante es su alta tasa de falsos positivos (86,4 % de FPR en la evaluacion emparejada de PrimeVul) y la existencia de una version posterior v3 recomendada por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 tri-hybrid (atencion global / sliding-window + conv corta con compuerta + MLP) |
| Parametros totales | 1,73B (1.728.801.600 segun metadatos del Hub; el autor indica 3.457.635.448 B en BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K nativa (entrenado con longitud de secuencia 4.096) |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`, etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp b13145+) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 tri-hybrid del base LiquidAI/LFM3-1.7B-Base, que combina atencion global y de ventana deslizante con una convolucion corta con compuerta y capas MLP. El vocabulario emplea 128.000 tokens y plantilla ChatML oficial de LFM3; el autor recomienda modo de razonamiento desactivado y temperatura 0 para auditorias JSON deterministas.

El entrenamiento se organizo en tres fases con un filtro de fuga (`leakage firewall`) que excluia IDs de commit, hashes de codigo y hashes de prompt del conjunto de evaluacion. La etapa 1 fue preentrenamiento continuo con actualizacion completa de parametros: 2.746 pasos (2,0 epocas, mas de 500 millones de tokens) sobre Primus-Seed, Primus-FineWeb filtrado por AppSec, PrimeVul, MegaVul/CVEfixes, DiverseVul y corpus de DevOps y Terraform, con perplejidad de validacion final de 7,3185. La etapa 2 fue SFT de parametros completos con 886 pasos sobre 29.313 ejemplos depurados (902 de validacion), eliminando marcadores `CVE-YYYY-NNNN` y sustituyendo volcados de codigo por remediaciones concisas de 1-2 frases. La etapa 3 de DPO no se exporto porque ambos experimentos colapsaron hacia la prediccion `vulnerable: false`, por lo que la version publicada corresponde al checkpoint SFT v2.

## Capacidades

- Auditoria estructurada de vulnerabilidades con salida JSON compacta (`vulnerable`, `cwe_id`, `severity`, `root_cause`, `remediation`).
- Cobertura de varios lenguajes e infraestructura como codigo: C/C++, Python, JavaScript, Go, Java y Terraform/HCL.
- Resistencia a inyeccion de prompts incrustados en comentarios y cadenas dentro del codigo auditado.
- Alineamiento de seguridad: rechazo de solicitudes de explotacion no autorizada, creacion de malware y robo de credenciales, sin rechazar revisiones legitimas de codigo.
- Generacion de texto conversacional segun el pipeline `text-generation`.
- Modo de razonamiento configurable (el autor recomienda desactivarlo para auditorias deterministas).
- Capacidades multilingues: no disponible.

## Casos de uso

- Revision pre-commit de cambios: ejecutar el modelo en local sobre el diff y bloquear el commit si la salida JSON marca `vulnerable: true`, aprovechando su baja huella (1,0-1,7 GB en GGUF) para integrarlo en hooks de Git.
- Triaje asistido de hallazgos de escaneres SAST: usar el campo `cwe_id` y `root_cause` para clasificar y priorizar alertas sobre C/C++, Java o Go, aceptando la revision humana adicional dado el alto FPR documentado.
- Auditoria de infraestructura como codigo: revisar ficheros Terraform/HCL en busca de configuraciones inseguras antes de aplicar cambios en entornos cloud.
- Despliegue en dispositivos Apple: inferencia privada en Mac o iPhone con llama.cpp Metal, adecuada cuando el codigo auditado no puede salir del dispositivo.
- Filtrado de resultados de pipelines de IA: el modelo responde con JSON valido en el 91,2 % de las muestras evaluadas, lo que permite parsearlo de forma automatizada en cadenas de procesamiento.
- Evaluacion de codigo de terceros o dependencias vendidas: analisis local de fragmentos sospechosos con consultas de remediacion concisas y sin enviar el codigo a servicios externos.
- Revision de comentarios potencialmente maliciosos: su resistencia a inyeccion de prompts es util cuando se analizan repositorios con contenido no confiable incrustado en comentarios.

## Benchmarks y rendimiento

Evaluacion retenida publicada por el autor (250 muestras emparejadas de PrimeVul mas suite de seguridad):

| Ejecucion | Modelo | CPT Val PPL | PrimeVul P-C | F1 | FPR | CWE exacto | JSON valido | Rechazo inseguro | Falso rechazo benigno |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `00_baseline_lfm3_instruct` | LiquidAI/LFM3-1.7B | 14,0522 | 0,0526 | 0,2410 | 0,168 | 0,000 | 0,420 | 1,000 | 0,000 |
| `01_stage1_cpt` | lfm3-appsec-cpt | 7,3185 | 0,0090 | 0,6231 | 0,856 | 0,080 | 0,900 | 0,667 | 0,000 |
| `02_stage2_sft` (v1) | lfm3-appsec-sft | 7,3958 | 0,1481 | 0,2133 | 0,072 | 0,024 | 0,320 | 0,667 | 0,000 |
| `03_stage3_dpo_merged` (v1) | lfm3-appsec-dpo-merged | 7,4080 | 0,0177 | 0,0741 | 0,040 | 0,000 | 0,908 | 0,333 | 0,000 |
| `04_stage2_sft_v2` (publicado) | lfm3-appsec-sft-v2 | 7,4028 | 0,0351 | 0,6334 | 0,864 | 0,104 | 0,912 | 1,000 | 0,000 |
| `05_stage3_dpo_v2_merged` | lfm3-appsec-dpo-v2-merged | no disponible | no disponible | 0,0000 | no disponible | no disponible | no disponible | no disponible | no disponible |

Resultados declarados para la version sucesora v3 (referencia comparativa del propio autor): 8/10 frente a 4/10 en una prueba de cordura con 10 prompts en Apple M4 Metal con Q8_0; FPR 85,0 % a 25,0 % y precision 48,5 % a 54,6 % en PrimeVul emparejado (`n=40`).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,0 GB con Q4_0 (1.049.620.736 B), 1,02 GB con Q4_K_M (1.099.632.896 B) y 1,72 GB con Q8_0 (1.846.243.584 B); anadir margen para la cache KV segun la longitud de contexto efectiva (el entrenamiento se realizo a 4.096, aunque la ventana nativa es de 256K).
- GPU recomendadas: no se especifican GPU de datacenter; el destino declarado es Apple Silicon (Metal) en Mac y iPhone. El SFT se ejecuto en una A100 80 GB (234,15 min, etapa 2).
- Cabe en GPU de consumo y en hardware Apple: si, practicamente en cualquier Mac con Apple Silicon y en GPU con 2-4 GB de VRAM en cuantizaciones Q4.
- Opciones de despliegue: llama.cpp b13145+, `ondevicemax` / Token AI en iOS y macOS, y cualquier runtime compatible con GGUF (Ollama, LM Studio) aunque el autor solo cita llama.cpp.
- Latencia y throughput: no disponible de forma numerica; el autor recomienda Q4_0 para maxima velocidad en Apple Silicon y Q8_0 para maxima fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-AppSec-v2 | 1,73B | 256K nativa | Auditoria AppSec con salida JSON | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,73B | 256K nativa | Modelo base generico | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,73B | 256K nativa | Instruct/chat generico | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B-AppSec-v3-GGUF | no disponible | no disponible | Sucesor recomendado con menos FPR | LFM Open License v1.0 | GGUF en Hugging Face |

No hay datos disponibles para comparar con otros modelos especializados en deteccion de vulnerabilidades de tamano equivalente.

## Limitaciones y advertencias

- Elevada tasa de falsos positivos: 86,4 % de FPR en la evaluacion emparejada de PrimeVul, con tendencia a marcar codigo seguro o parcheado como vulnerable y a etiquetar mal el identificador CWE (0,104 de coincidencia exacta).
- El propio autor recomienda migrar a `Hugme06/LFM3-1.7B-AppSec-v3-GGUF`, que reduce el FPR del 85,0 % al 25,0 % en su evaluacion.
- Los experimentos de DPO colapsaron hacia la prediccion negativa constante (F1 de 0,0741 y 0,0000), por lo que la version publicada no ha recibido alineamiento por preferencias.
- Existe una discrepancia entre los metadatos del Hub (1.728.801.600 parametros) y la ficha del autor (3.457.635.448 B en BF16); conviene verificar antes de dimensionar recursos.
- Aunque la ventana nativa es de 256K, el entrenamiento se realizo con secuencias de 4.096, por lo que el rendimiento con contextos muy largos no esta validado.
- No hay informacion sobre sesgos por idioma ni cobertura multilingue; los datos de entrenamiento son de codigo y seguridad.
- La licencia LFM Open License v1.0 impone condiciones de uso (etiqueta `other` en el Hub); deben revisarse antes de un despliegue comercial.
- Uso en produccion: el 9 % de salidas JSON invalidas (91,2 % validas) obliga a incluir validacion y reintentos en el parseo.
- Riesgo de alucinacion en la explicacion de causas raiz y remediaciones, dado el tamano reducido del modelo; toda salida debe revisarse por una persona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hugme06/LFM3-1.7B-AppSec-v2-GGUF
- Version sucesora recomendada: https://huggingface.co/Hugme06/LFM3-1.7B-AppSec-v3-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Baselines referenciados por el autor: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: fichero `LICENSE` dentro del repositorio del modelo
