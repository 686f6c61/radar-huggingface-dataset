# ExecuteAI-ApS/E-Frame-Banking

## Resumen

E-Frame Banking es una capa de adaptación soberana orientada al sector bancario y financiero, desarrollada por la empresa danesa ExecuteAI ApS sobre su modelo fundacional propietario ExecuteAI-1 PRO. El modelo se presenta como un foundation de cumplimiento normativo entrenado con 4.612 estatutos oficiales de la UE y del espacio nórdico, con el objetivo de asistir en tareas de asesoramiento financiero, verificación documental, cálculo crediticio y recuperación KYC/AML.

La relevancia del proyecto radica en su enfoque de custodia y cumplimiento: el autor afirma que los pesos del modelo no se alojan en Hugging Face ni en infraestructura estadounidense, sino exclusivamente en EuroHPC LUMI-G/LUMI-O (Finlandia) y en custodia cifrada en Dinamarca, con entrega on-premise. El repositorio de Hugging Face actúa únicamente como ficha de producto y referencia de verificación criptográfica, no como distribución de pesos.

No se publican datos sobre arquitectura interna, número de parámetros, longitud de contexto ni proceso de entrenamiento detallado, por lo que la evaluación técnica queda limitada a la información declarada por el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor la describe como capa de adaptación soberana sobre el modelo fundacional ExecuteAI-1 PRO) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, da, sv, no, fi |
| Licencia | executeai-sovereign-enterprise-license (propietaria, enlace: https://www.executeai.software/license/) |
| Formato de pesos | No disponible en el repositorio; el artefacto referenciado es `eframe_banking_sovereign_layer.pt` (31,52 MB / 33.054.643 bytes), con huella SHA3-384 `647dd21f99761d580bb7597f6f26076d74e1ae0878c71805ee97df4cb3c2b54534224b27900fca6f4e9eefa2cb6acf74` |

## Arquitectura y entrenamiento

El autor no detalla la arquitectura del modelo base (no se indica si es transformer denso, MoE, híbrido u otra variante). La model card describe una arquitectura de propiedad en tres capas: una capa fundacional preentrenada en EuroHPC LUMI-G con 55.000+ horas de GPU asignadas sobre marcos estatutarios de la UE y nórdicos; una capa intermedia de cumplimiento determinista y zero-trust que impone registros de auditoría inmutables SHA3-384 tipo WORM (Art. 12 del EU AI Act), puertas de aprobación humana (Art. 14), defensa contra prompt injection indirecto adaptativo v2 con parámetro k de 1 a 15, controles post-cuánticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA), y llamadas deterministas MCP/API a motores de cálculo aprobados; y una capa final de adaptación privada entrenada dentro de la infraestructura del cliente.

No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. El artefacto de adaptación referenciado ocupa 31,52 MB, lo que sugiere una capa de ajuste ligera (posiblemente LoRA o similar) más que un modelo completo, aunque el autor no lo confirma explícitamente.

## Capacidades

- Asistencia en asesoramiento financiero y bancario sobre legislación europea y nórdica.
- Verificación documental y cumplimiento normativo (EU AI Act, DORA, NIS2, GDPR, AMLR/AMLD6, CRR III/CRD VI, MiFID II).
- Recuperación KYC/AML integrada mediante llamadas deterministas a motores externos.
- Cálculo determinista delegado a motores de cálculo aprobados vía MCP/API.
- Defensa frente a prompt injection indirecto adaptativo (v2, k=1..15).
- Registro de auditoría inmutable con huellas SHA3-384.
- Controles criptográficos post-cuánticos (ML-KEM, ML-DSA).
- Multilingüe en inglés, danés, sueco, noruego y finés.
- Soporte de tool calling mediante MCP/API hacia sistemas empresariales aprobados.
- Capacidad de despliegue en enclave on-premise o nube privada europea con air-gap.

## Casos de uso

- Asesoramiento hipotecario y crediticio: el modelo puede asistir en la evaluación de solicitudes aplicando CRR III/CRD VI y normativa nórdica de supervisión, delegando los cálculos deterministas en motores aprobados para garantizar reproducibilidad y trazabilidad.
- Verificación documental KYC/AML: integrado en un flujo de onboarding bancario, recupera y contrasta documentación del cliente frente a listas y expedientes internos, dejando registro WORM con huella SHA3-384 para auditoría regulatoria.
- Cumplimiento DORA y NIS2 en entidades financieras: sirve como capa de consulta y generación de informes sobre obligaciones de resiliencia operativa y notificación de incidentes, con aprobación humana obligatoria antes de emitir conclusiones.
- Atención al cliente regulada en banca: gestiona conversaciones multilingües (en, da, sv, no, fi) sobre productos y condiciones, con salvaguardas frente a prompt injection y registro íntegro de cada interacción.
- Análisis de políticas internas corporativas: la capa 3 permite entrenar adaptaciones privadas sobre normativa interna del banco sin que los datos salgan de su infraestructura, manteniendo residencia y propiedad intelectual.
- Auditoría y due diligence de proveedores: el CISO puede verificar la huella SHA3-384 del paquete entregado desde EuroHPC Finlandia para confirmar integridad de la cadena de suministro sin que los pesos atraviesen jurisdicción estadounidense.
- Despliegue en entornos air-gapped: en banca central o entidades con requisitos de aislamiento, el modelo se instala en enclaves hardware-isolated sin llamadas externas ni telemetría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el autor no publica tamaño de parámetros ni requisitos de memoria).
- GPU recomendadas: no disponible. El entrenamiento se realizó en EuroHPC LUMI-G (supercomputadora con aceleradores AMD MI250X), pero no se especifican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entrega on-premise o en nube privada europea; el autor menciona integración mediante MCP/API y despliegue en enclaves hardware-isolated con capacidad air-gap. No se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (modelos financieros soberanos europeos). El autor no publica benchmarks ni especificaciones de arquitectura que permitan contrastar con alternativas como modelos financieros abiertos o soluciones de cumplimiento propietarias. Se indica "no disponible".

## Limitaciones y advertencias

- Los pesos del modelo no están disponibles en Hugging Face; el repositorio es únicamente una ficha de producto. La evaluación independiente del modelo no es posible sin acceso comercial.
- No se publican arquitectura, número de parámetros, contexto ni datos de entrenamiento, lo que impide verificar las afirmaciones técnicas del autor.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones independientes publicadas.
- La licencia es propietaria (executeai-sovereign-enterprise-license) y restringe el uso comercial a los términos del proveedor; es necesario revisar el enlace de licencia antes de cualquier despliegue.
- El alcance lingüístico se limita a en, da, sv, no y fi; no se declara soporte para español ni otros idiomas.
- Las afirmaciones sobre cumplimiento (EU AI Act, DORA, NIS2, GDPR, inmunidad al US CLOUD Act) son declaraciones del proveedor y no han sido verificadas por un tercero independiente en la información disponible.
- El artefacto referenciado (31,52 MB) sugiere una capa de adaptación, no un modelo completo; el comportamiento real depende del modelo fundacional ExecuteAI-1 PRO, cuyas especificaciones no se detallan.
- La fecha de creación del repositorio (2026-12-18) y el estado "COMPLETED" declarado por el autor no han podido contrastarse con fuentes independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Banking
- Página oficial del producto: https://www.executeai.software/e-frame/banking/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing de seguridad y arquitectura: https://executeai.neetocal.com/meet-executeai
- Contacto directo: Steffen Kirkegaard, CEO, ExecuteAI ApS (steffen@executeai.software)
