# ExecuteAI-ApS/E-Frame-Energy

## Resumen

E-Frame-Energy es una ficha de producto ejecutiva publicada en Hugging Face por ExecuteAI ApS (Dinamarca) para un modelo fundacional orientado a inteligencia soberana en el sector energético: documentación de operaciones de red, planificación de mantenimiento de activos offshore y eólicos, presentaciones regulatorias y flujos OT/IT resilientes bajo NIS2 y CER. El repositorio no contiene pesos: se describe explícitamente como una hoja de producto y referencia de verificación criptográfica, con los pesos alojados exclusivamente en infraestructura europea (EuroHPC LUMI-G/LUMI-O, Finlandia, y custodia cifrada en Dinamarca) y entregados en despliegues on-premise o enclaves privados de la UE.

El modelo se presenta como una adaptación vertical del motor fundacional ExecuteAI-1 PRO, entrenado según el autor en EuroHPC LUMI-G con más de 55.000 GPU-horas. La propuesta diferencial no es arquitectónica, sino de cumplimiento y cadena de suministro: ausencia de pesos en jurisdicción estadounidense, controles post-cuánticos NIST FIPS 203/204, registros de auditoría inmutables SHA3-384 y puertas de aprobación humana alineadas con el Reglamento de IA de la UE. No se publican parámetros, longitud de contexto ni arquitectura en la información disponible.

La relevancia actual radica en el nicho de operadores de infraestructura crítica europea sujetos a NIS2, DORA y el Reglamento de IA, que necesitan modelos desplegables en entornos air-gapped sin dependencia de proveedores cloud extracomunitarios. La ficha debe leerse con cautela: no hay artefactos descargables, benchmarks ni especificaciones técnicas verificables en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, danes, sueco, noruego, finlandes |
| Licencia | executeai-sovereign-enterprise-license (licencia propietaria; enlace en la model card) |
| Formato de pesos | No disponible (el repositorio no aloja pesos; solo hoja de producto y referencia de verificacion) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo (transformer, MoE, SSM u otra). El autor indica que deriva de un motor fundacional denominado ExecuteAI-1 PRO, preentrenado en EuroHPC LUMI-G sobre marcos estatutarios europeos y nórdicos, con una asignación declarada de más de 55.000 GPU-horas. No se especifican número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

La propuesta técnica se articula en tres capas según la model card: (1) el modelo fundacional entrenado en LUMI-G; (2) un arnés determinista de cumplimiento y zero-trust que incluye registros de auditoría WORM con SHA3-384, puertas de aprobación humana conforme al artículo 14 del Reglamento de IA, defensa frente a inyección indirecta de prompts adaptativa (parámetro k de 1 a 15), controles criptográficos post-cuánticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA), y llamadas deterministas MCP/API a motores de cálculo empresariales aprobados; y (3) capas de adaptación privadas entrenadas dentro de la infraestructura del cliente. Ninguno de estos componentes se distribuye en el repositorio.

## Capacidades

- Generación de texto en inglés, danés, sueco, noruego y finés, orientada a documentación técnica y regulatoria del sector energético.
- Redacción y revisión de documentación de operaciones de red y activos offshore.
- Planificación de mantenimiento de activos eólicos y offshore según el resumen ejecutivo de la model card.
- Elaboración de presentaciones regulatorias y flujos de trabajo OT/IT.
- Llamadas deterministas a motores de cálculo empresariales mediante MCP/API aprobados (según la capa 2 descrita).
- Registro de auditoría inmutable y puertas de aprobación humana integradas en el arnés de cumplimiento.
- Controles de seguridad post-cuánticos y RBAC estricto en el entorno de despliegue.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento explícito.

## Casos de uso

- Documentación regulatoria para operadores de red: generación y revisión de informes y presentaciones exigidas por NIS2 y la Directiva CER, con trazabilidad mediante registros SHA3-384 que facilitan la evidencia de auditoría ante el regulador.
- Planificación de mantenimiento de parques eólicos offshore: el modelo redacta planes de intervención y resúmenes de estado de activos a partir de documentación técnica interna, manteniendo los datos dentro del enclave del cliente.
- Atención a operadores en sala de control: asistencia en consultas sobre procedimientos OT/IT con contexto documental corporativo, desplegado on-premise para evitar llamadas a APIs externas.
- Cumplimiento DORA en entidades financieras con exposición energética: análisis de documentación de terceros y proveedores críticos con controles de aprobación humana antes de cualquier salida accionable.
- Entornos air-gapped de subestaciones y plantas: inferencia local sin telemetría ni conectividad exterior, requisito habitual en infraestructura crítica clasificada.
- Adaptación a políticas corporativas dinámicas: la capa 3 permite entrenar adaptadores privados con conocimiento interno del operador sin salir de su infraestructura, preservando la residencia de datos.
- Evaluación de proveedores y cadena de suministro: revisión de documentación contractual y técnica con controles post-cuánticos y RBAC para separar roles de lectura y aprobación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible. El entrenamiento se realizó según el autor en EuroHPC LUMI-G (AMD Instinct MI250X), pero no se detallan requisitos de inferencia.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: entrega on-premise o en enclave privado de nube europea según el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos, checkpoints ni binarios: es una hoja de producto. No es posible descargar ni evaluar el modelo desde esta fuente.
- No se publican arquitectura, número de parámetros, longitud de contexto ni cuantizaciones, lo que impide estimar requisitos de hardware o rendimiento.
- No hay benchmarks ni evaluaciones independientes; todas las afirmaciones de cumplimiento y seguridad provienen del propio autor.
- La huella de verificación SHA3-384 estaba pendiente de publicación en el momento de la información disponible (estado declarado: finalización el 18 de diciembre de 2026).
- La licencia es propietaria (executeai-sovereign-enterprise-license); el uso comercial requiere acceso contractual a través de ExecuteAI Hub y no se detallan términos en el repositorio.
- Cobertura lingüística limitada a cinco idiomas del norte de Europa; no se declara soporte de español.
- Riesgo de alucinación no evaluado; el arnés de cumplimiento descrito no sustituye la verificación humana en decisiones operativas sobre infraestructura crítica.
- Las afirmaciones sobre inmunidad al CLOUD Act, cumplimiento del Reglamento de IA o certificaciones son declaraciones del proveedor y no están respaldadas por documentación técnica verificable en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Energy
- Página oficial del producto: https://www.executeai.software/e-frame/energy/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing de seguridad y arquitectura: https://executeai.neetocal.com/meet-executeai
